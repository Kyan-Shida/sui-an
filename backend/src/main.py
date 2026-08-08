from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
import uvicorn

from src.api import router as api_router
from src.config import APP_NAME, APP_VERSION, APP_HOST, APP_PORT

app = FastAPI(title=APP_NAME, version=APP_VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

# 静态文件服务
static_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'frontend', 'dist')
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
async def root():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "岁安 - 多智能体记忆系统 API"}

@app.get("/health")
async def health_check():
    return {"status": "ok", "timestamp": "2024-01-01T12:00:00Z"}

if __name__ == "__main__":
    uvicorn.run(app, host=APP_HOST, port=APP_PORT)
