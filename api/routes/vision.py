from fastapi import APIRouter
from pydantic import BaseModel
from services.car_control import car_controller

router = APIRouter()

class VisionRequest(BaseModel):
    camera_id: str  # 例如: "OMS_REAR_LEFT"
    image_base64: str

@router.post("/analyze_cabin")
async def analyze_cabin_state(request: VisionRequest):
    """
    结合车内 DMS/OMS 摄像头实现的座舱视觉理解 (VLM)
    """
    # 模拟 VLM 视觉大模型识别逻辑
    detected_events = []
    actions_taken = []
    
    # 场景：检测到后排宝宝睡着了
    if request.camera_id.startswith("OMS_REAR"):
        detected_events.append("child_sleeping")
        
        # 主动生成关怀策略并下发车控指令
        car_controller.execute_command("SET_MEDIA_VOLUME", 10)  # 调低音量
        car_controller.execute_command("CLOSE_WINDOWS", "ALL")  # 关闭车窗
        actions_taken.extend(["降低媒体音量", "关闭车窗"])

    return {
        "status": "success",
        "detected_events": detected_events,
        "active_care_triggered": True if actions_taken else False,
        "actions_taken": actions_taken,
        "tts_message": "检测到后排宝宝睡着了，已为您自动调低媒体音量并关闭车窗。" if actions_taken else ""
    }
