# Nova-C Cloud AI Hub

这是 Nova-C 新一代原生 AI 智能座舱的云端大模型枢纽服务。
通过“端云协同”架构，为基于高通骁龙 8295 和 AAOS 深度定制的车机端提供 LLM 与 VLM 算力支持。

## 核心功能
- **复杂多轮对话与推理**：基于 MiMo API 等高级大模型接口，处理闲聊、行程规划、车辆故障自诊断。
- **座舱多模态视觉理解**：结合 DMS/OMS 摄像头数据，识别乘客情绪及后排儿童状态。
- **车控指令分发**：生成并下发精准车控指令至 NXP S32G 车控网关。

## 快速启动
1. 安装依赖: `pip install -r requirements.txt`
2. 配置环境变量 (API 密钥与网关地址)
3. 启动服务: `uvicorn main:app --reload --host 0.0.0.0 --port 8000`
