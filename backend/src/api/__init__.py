from fastapi import APIRouter
from src.api.chat import router as chat_router
from src.api.workflow import router as workflow_router

router = APIRouter()

router.include_router(chat_router, prefix="/chat", tags=["chat"])
router.include_router(workflow_router, prefix="/workflow", tags=["workflow"])
