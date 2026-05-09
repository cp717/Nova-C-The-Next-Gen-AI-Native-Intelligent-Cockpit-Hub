from fastapi import APIRouter
from pydantic import BaseModel
from services.car_control import car_controller

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: str
    user_input: str
    vehicle_state: dict = {}

@router.post("/intent")
async def handle_chat_intent(request: ChatRequest):
    """
    处理复杂多轮闲聊、行程规划与故障自诊断
    """
    # 模拟大模型 (LLM) 推理结果
    intent_action = "NONE"
    intent_value = None
    reply_text = f"收到您的指令：{request.user_input}。正在为您规划最优路线。"
    
    # 模拟车控意图提取
    if "冷" in request.user_input or "空调" in request.user_input:
        intent_action = "SET_AC_TEMP"
        intent_value = 24
        reply_text = "好的，已经为您将空调温度调至 24 度。"

    # 端云协同：下发指令到 S32G 车控网关
    if intent_action != "NONE":
        car_controller.execute_command(intent_action, intent_value)
        
    return {
        "status": "success",
        "reply": reply_text,
        "action_executed": intent_action
    }
