from fastapi import APIRouter, File, UploadFile, Form, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
import base64
import sqlite3
import os

from src.core.main import process_message
from src.models import db_instance
from src.utils.workflow_visualizer import workflow_viz

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    user_id: Optional[int] = None
    conversation_id: Optional[int] = None

class ChatResponse(BaseModel):
    response: str
    intent: str
    conversation_id: Optional[int] = None

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        result = process_message(
            user_input=request.message,
            user_id=request.user_id,
            conversation_id=request.conversation_id
        )
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/image", response_model=ChatResponse)
async def chat_with_image(
    message: str = Form(None),
    user_id: int = Form(None),
    conversation_id: int = Form(None),
    image: UploadFile = File(...)
):
    try:
        image_data = await image.read()
        image_base64 = base64.b64encode(image_data).decode("utf-8")

        result = process_message(
            user_input=message or "请描述这张图片",
            user_id=user_id,
            conversation_id=conversation_id,
            has_image=True,
            image_data=image_base64
        )
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_history(user_id: Optional[int] = Query(None, description="用户ID，不传则返回所有")):
    try:
        from src.config import DATA_DIR
        db_path = os.path.join(DATA_DIR, "sui_an.db")
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM users ORDER BY created_at")
        users = [dict(row) for row in cursor.fetchall()]
        
        if user_id:
            cursor.execute("""
                SELECT c.*, u.username 
                FROM conversations c 
                JOIN users u ON c.user_id = u.id 
                WHERE u.id = ? 
                ORDER BY c.created_at
            """, (user_id,))
            conversations = [dict(row) for row in cursor.fetchall()]
            
            if conversations:
                conv_ids = [c['id'] for c in conversations]
                placeholders = ','.join('?' * len(conv_ids))
                cursor.execute(f"""
                    SELECT m.* 
                    FROM messages m 
                    WHERE m.conversation_id IN ({placeholders})
                    ORDER BY m.created_at
                """, conv_ids)
                messages = [dict(row) for row in cursor.fetchall()]
            else:
                messages = []
        else:
            cursor.execute("""
                SELECT c.*, u.username 
                FROM conversations c 
                JOIN users u ON c.user_id = u.id 
                ORDER BY c.created_at
            """)
            conversations = [dict(row) for row in cursor.fetchall()]
            
            cursor.execute("SELECT * FROM messages ORDER BY created_at")
            messages = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        
        return {
            "users": users,
            "conversations": conversations,
            "messages": messages,
            "filter_user_id": user_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
