from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from src.agent import decision_agent, chat_agent, memory_agent, vision_agent
from src.models import db_instance
from src.utils.workflow_visualizer import workflow_viz

class AgentState(TypedDict):
    user_input: str
    intent: str
    response: str
    conversation_id: int
    user_id: int
    has_image: bool
    image_data: str

def route_node(state: AgentState) -> AgentState:
    workflow_viz.log_routing("START", "DECISION", "开始意图识别")
    
    intent = decision_agent.decide(state["user_input"], state.get("has_image", False))
    state["intent"] = intent
    
    workflow_viz.log_routing("DECISION", intent.upper(), f"识别意图: {intent}")
    
    return state

def chat_node(state: AgentState) -> AgentState:
    workflow_viz.log_routing("ROUTE", "CHAT", "执行普通对话")
    
    result = chat_agent.chat(
        user_input=state["user_input"],
        conversation_id=state.get("conversation_id"),
        user_id=state.get("user_id")
    )
    state["response"] = result["response"]
    return state

def memory_node(state: AgentState) -> AgentState:
    workflow_viz.log_routing("ROUTE", "MEMORY", "执行回忆引导")
    
    result = memory_agent.recall(
        user_input=state["user_input"],
        conversation_id=state.get("conversation_id"),
        user_id=state.get("user_id")
    )
    state["response"] = result["response"]
    return state

def vision_node(state: AgentState) -> AgentState:
    workflow_viz.log_routing("ROUTE", "VISION", "执行图片理解")
    
    result = vision_agent.process_image(
        image_data=state["image_data"],
        user_input=state["user_input"],
        conversation_id=state.get("conversation_id"),
        user_id=state.get("user_id")
    )
    state["response"] = result["response"]
    return state

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("route", route_node)
    graph.add_node("chat", chat_node)
    graph.add_node("memory", memory_node)
    graph.add_node("vision", vision_node)

    graph.set_entry_point("route")

    graph.add_conditional_edges(
        "route",
        lambda x: x["intent"],
        {
            "chat": "chat",
            "memory": "memory",
            "vision": "vision"
        }
    )

    graph.add_edge("chat", END)
    graph.add_edge("memory", END)
    graph.add_edge("vision", END)

    return graph.compile()

agent_graph = build_graph()

def process_message(
    user_input: str,
    user_id: int = None,
    conversation_id: int = None,
    has_image: bool = False,
    image_data: str = None
) -> dict:
    workflow_viz.start_workflow(user_input, user_id)
    
    if user_id is None:
        user_id = 1
    
    user = db_instance.get_user(f"user_{user_id}")
    if not user:
        workflow_viz.log_database_operation("CREATE", "users", {"username": f"user_{user_id}"})
        user = db_instance.create_user(f"user_{user_id}")
    else:
        workflow_viz.log_database_operation("READ", "users", {"id": user.id, "username": user.username})
    
    if not conversation_id:
        workflow_viz.log_database_operation("CREATE", "conversations", {"user_id": user.id})
        conversation = db_instance.create_conversation(user.id)
        conversation_id = conversation.id
    
    initial_state = {
        "user_input": user_input,
        "intent": "chat",
        "response": "",
        "conversation_id": conversation_id,
        "user_id": user_id,
        "has_image": has_image,
        "image_data": image_data
    }

    workflow_viz.add_step(
        step_id="LANGGRAPH",
        step_name="LangGraph执行",
        step_type="framework",
        data={
            "description": "LangGraph 开始执行状态机",
            "initial_state": initial_state
        }
    )
    
    result = agent_graph.invoke(initial_state)
    
    workflow_viz.log_database_operation("CREATE", "messages", {
        "conversation_id": conversation_id,
        "user_message": user_input,
        "assistant_response": result["response"],
        "intent": result["intent"]
    })
    
    workflow_viz.log_vector_store(
        operation="ADD",
        text=f"User: {user_input}\nAssistant: {result['response']}",
        query=None,
        results=None
    )
    
    workflow_viz.end_workflow(result["response"])

    return {
        "response": result["response"],
        "intent": result["intent"],
        "conversation_id": conversation_id
    }
