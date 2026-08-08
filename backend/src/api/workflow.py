from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
import json
import os
import glob
import asyncio

from src.utils.workflow_visualizer import workflow_viz

router = APIRouter()

@router.get("/latest")
async def get_latest_workflow():
    try:
        from src.config import LOG_DIR
        workflow_files = glob.glob(os.path.join(LOG_DIR, "workflow_*.json"))

        if not workflow_files:
            return {"workflow_id": 0, "steps": []}

        latest_file = max(workflow_files, key=os.path.getmtime)

        with open(latest_file, 'r', encoding='utf-8') as f:
            workflow_data = json.load(f)

        return workflow_data
    except Exception as e:
        return {"workflow_id": 0, "steps": [], "error": str(e)}

@router.get("/stream")
async def workflow_stream():
    """SSE 实时推送工作流更新"""
    async def event_generator():
        queue = asyncio.Queue()

        def callback(data: str):
            try:
                asyncio.get_event_loop().call_soon_threadsafe(queue.put_nowait, data)
            except Exception:
                pass

        unsubscribe = workflow_viz.subscribe(callback)

        current_data = workflow_viz.get_current_workflow_data()
        if current_data and current_data.get("steps"):
            yield f"data: {json.dumps(current_data, ensure_ascii=False)}\n\n"

        try:
            while True:
                try:
                    data = await asyncio.wait_for(queue.get(), timeout=30.0)
                    yield f"data: {data}\n\n"
                except asyncio.TimeoutError:
                    yield ":heartbeat\n\n"
        except asyncio.CancelledError:
            pass
        finally:
            unsubscribe()

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )

@router.get("/history")
async def get_workflow_history(limit: int = 20):
    """获取历史工作流列表"""
    return workflow_viz.get_workflow_history(limit)

@router.get("/detail/{workflow_id}")
async def get_workflow_by_id(workflow_id: int):
    """获取指定工作流的完整数据"""
    try:
        from src.config import LOG_DIR
        workflow_files = glob.glob(os.path.join(LOG_DIR, f"workflow_{workflow_id}_*.json"))

        if not workflow_files:
            raise HTTPException(status_code=404, detail="工作流不存在")

        latest_file = max(workflow_files, key=os.path.getmtime)

        with open(latest_file, 'r', encoding='utf-8') as f:
            workflow_data = json.load(f)

        return workflow_data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
