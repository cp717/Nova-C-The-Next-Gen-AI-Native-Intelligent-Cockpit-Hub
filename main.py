from fastapi import FastAPI
from api.routes import chat, vision
from core.config import settings

app = FastAPI(
    title="Nova-C AI Hub",
    description="整车级 AI 核心中枢云端服务",
    version="1.0.0"
)

# 注册座舱智能路由
app.include_router(chat.router, prefix="/api/v1/chat", tags=["多模态对话系统"])
app.include_router(vision.router, prefix="/api/v1/vision", tags=["座舱视觉理解"])

@app.get("/health")
async def health_check():
    return {
        "status": "online", 
        "system": "Nova-C Cloud Core", 
        "environment": settings.ENVIRONMENT,
        "s32g_gateway": settings.S32G_GATEWAY_URL
    }
