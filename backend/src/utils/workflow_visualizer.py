import json
import os
import time
import asyncio
from datetime import datetime
from typing import Dict, List, Any, Callable
from src.config import LOG_DIR

class WorkflowVisualizer:
    """工作流可视化器 - 记录和展示完整的执行流程，支持SSE实时推送"""

    def __init__(self):
        self.log_dir = LOG_DIR
        os.makedirs(self.log_dir, exist_ok=True)
        self.current_workflow = []
        self.workflow_id = 0
        self.step_timers = {}
        self._subscribers: List[Callable] = []
        self._current_workflow_data = None

    def subscribe(self, callback: Callable):
        """订阅工作流更新（用于SSE推送）"""
        self._subscribers.append(callback)
        return lambda: self._subscribers.remove(callback)

    def _notify_subscribers(self):
        """通知所有订阅者"""
        if self._current_workflow_data:
            data = json.dumps(self._current_workflow_data, ensure_ascii=False)
            for callback in self._subscribers[:]:
                try:
                    callback(data)
                except Exception:
                    pass

    def _update_workflow_data(self):
        """更新当前工作流数据并通知订阅者"""
        self._current_workflow_data = {
            "workflow_id": self.workflow_id,
            "timestamp": datetime.now().isoformat(),
            "total_steps": len(self.current_workflow),
            "steps": self.current_workflow
        }
        self._notify_subscribers()

    def start_workflow(self, user_input: str, user_id: int = None):
        """开始一个新的工作流"""
        self.workflow_id += 1
        self.current_workflow = []
        self.step_timers = {}

        self.add_step(
            step_id="START",
            step_name="用户输入",
            step_type="input",
            data={
                "user_input": user_input,
                "user_id": user_id,
                "description": f"用户 {user_id} 发送消息"
            },
            status="completed"
        )

    def add_step(self, step_id: str, step_name: str, step_type: str,
                 data: Dict[str, Any], status: str = "running"):
        """添加一个工作流步骤"""
        now = time.time()

        if step_id in self.step_timers:
            prev_start = self.step_timers[step_id]
            duration_ms = round((now - prev_start) * 1000, 2)
            for step in self.current_workflow:
                if step["step_id"] == step_id and "duration_ms" not in step:
                    step["duration_ms"] = duration_ms

        self.step_timers[step_id] = now

        step = {
            "step_id": step_id,
            "step_name": step_name,
            "step_type": step_type,
            "data": data,
            "status": status,
            "timestamp": datetime.now().isoformat(),
            "duration_ms": None
        }
        self.current_workflow.append(step)
        self._update_workflow_data()
        return step

    def complete_step(self, step_id: str):
        """完成一个步骤并计算耗时"""
        now = time.time()
        if step_id in self.step_timers:
            duration_ms = round((now - self.step_timers[step_id]) * 1000, 2)
            for step in self.current_workflow:
                if step["step_id"] == step_id and step["status"] == "running":
                    step["status"] = "completed"
                    step["duration_ms"] = duration_ms
                    break
            del self.step_timers[step_id]
            self._update_workflow_data()

    def log_decision(self, user_input: str, intent: str, prompt: str, response: str):
        """记录决策Agent的执行过程"""
        step_id = "DECISION"
        self.add_step(
            step_id=step_id,
            step_name="意图识别",
            step_type="agent",
            data={
                "agent": "DecisionAgent",
                "input": user_input,
                "prompt": prompt,
                "llm_response": response,
                "result": intent,
                "description": f"识别用户意图为: {intent}"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_chat(self, user_input: str, prompt: str, response: str,
                 memories: List[Dict] = None):
        """记录Chat Agent的执行过程"""
        step_id = "CHAT"
        self.add_step(
            step_id=step_id,
            step_name="普通对话",
            step_type="agent",
            data={
                "agent": "ChatAgent",
                "input": user_input,
                "prompt": prompt,
                "llm_response": response,
                "memories_used": memories or [],
                "description": "执行普通对话"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_memory_recall(self, user_input: str, prompt: str, response: str,
                          search_results: List[Dict]):
        """记录Memory Agent的执行过程"""
        step_id = "MEMORY"
        self.add_step(
            step_id=step_id,
            step_name="回忆引导",
            step_type="agent",
            data={
                "agent": "MemoryAgent",
                "input": user_input,
                "prompt": prompt,
                "llm_response": response,
                "search_results": search_results,
                "description": f"从记忆库检索到 {len(search_results)} 条相关记忆"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_vision(self, user_input: str, prompt: str, response: str,
                   image_data: str = None):
        """记录Vision Agent的执行过程"""
        step_id = "VISION"
        self.add_step(
            step_id=step_id,
            step_name="图片理解",
            step_type="agent",
            data={
                "agent": "VisionAgent",
                "input": user_input,
                "prompt": prompt,
                "llm_response": response,
                "has_image": image_data is not None,
                "description": "处理图片输入"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_database_operation(self, operation: str, table: str, data: Dict):
        """记录数据库操作"""
        step_id = f"DB_{operation}_{table}"
        self.add_step(
            step_id=step_id,
            step_name="数据库操作",
            step_type="database",
            data={
                "operation": operation,
                "table": table,
                "data": data,
                "description": f"{operation} 操作表 {table}"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_vector_store(self, operation: str, text: str = None,
                        query: str = None, results: List = None):
        """记录向量存储操作"""
        step_id = f"VECTOR_{operation}"
        self.add_step(
            step_id=step_id,
            step_name="向量存储",
            step_type="vector_store",
            data={
                "operation": operation,
                "text": text,
                "query": query,
                "results": results,
                "description": f"向量存储 {operation} 操作"
            },
            status="running"
        )
        self.complete_step(step_id)

    def log_routing(self, from_node: str, to_node: str, condition: str = None):
        """记录路由决策"""
        step_id = f"ROUTE_{from_node}_{to_node}"
        self.add_step(
            step_id=step_id,
            step_name="路由",
            step_type="routing",
            data={
                "from": from_node,
                "to": to_node,
                "condition": condition,
                "description": f"从 {from_node} 路由到 {to_node}"
            },
            status="running"
        )
        self.complete_step(step_id)

    def end_workflow(self, final_response: str):
        """结束工作流"""
        total_duration = 0
        for step in self.current_workflow:
            if step.get("duration_ms"):
                total_duration += step["duration_ms"]

        self.add_step(
            step_id="END",
            step_name="完成",
            step_type="output",
            data={
                "final_response": final_response,
                "total_steps": len(self.current_workflow),
                "total_duration_ms": round(total_duration, 2),
                "description": "工作流执行完成"
            },
            status="completed"
        )

        self._save_workflow()

    def _save_workflow(self):
        """保存工作流到文件"""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = f"workflow_{self.workflow_id}_{timestamp}.json"
        filepath = os.path.join(self.log_dir, filename)

        workflow_data = {
            "workflow_id": self.workflow_id,
            "timestamp": datetime.now().isoformat(),
            "total_steps": len(self.current_workflow),
            "steps": self.current_workflow
        }

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(workflow_data, f, ensure_ascii=False, indent=2)

    def get_current_workflow(self) -> List[Dict]:
        """获取当前工作流"""
        return self.current_workflow

    def get_current_workflow_data(self) -> Dict:
        """获取当前工作流完整数据（用于SSE推送）"""
        return self._current_workflow_data or {
            "workflow_id": self.workflow_id,
            "timestamp": datetime.now().isoformat(),
            "total_steps": len(self.current_workflow),
            "steps": self.current_workflow
        }

    def get_workflow_history(self, limit: int = 20) -> List[Dict]:
        """获取历史工作流列表"""
        try:
            workflow_files = []
            for f in os.listdir(self.log_dir):
                if f.startswith('workflow_') and f.endswith('.json'):
                    filepath = os.path.join(self.log_dir, f)
                    mtime = os.path.getmtime(filepath)
                    workflow_files.append((mtime, filepath))
            
            workflow_files.sort(reverse=True)
            workflows = []
            for _, filepath in workflow_files[:limit]:
                with open(filepath, 'r', encoding='utf-8') as f:
                    workflows.append(json.load(f))
            return workflows
        except Exception:
            return []

workflow_viz = WorkflowVisualizer()
