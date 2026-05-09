import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENVIRONMENT: str = "development"
    
    # 大模型接口配置 (如 MiMo API)
    MIMO_API_KEY: str = os.getenv("MIMO_API_KEY", "your-mimo-api-key")
    MIMO_BASE_URL: str = os.getenv("MIMO_BASE_URL", "https://api.mimo.example.com/v1")
    
    # 车辆底层网关 (对应 NXP S32G 异构架构)
    S32G_GATEWAY_URL: str = os.getenv("S32G_GATEWAY_URL", "http://10.0.0.1:9090")

settings = Settings()
