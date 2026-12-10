# AI Capability Platform

AI 能力开放平台，为内部团队与外部业务方提供统一的 AI 能力目录、产品解决方案、数字员工资产门户和业务 API 网关。Web 控制台采用项目根目录的 DESIGN.md 设计规范。

## Web 控制台

启动后访问 http://localhost:8000/，包含：

- 工作台：推理服务概览、车辆 OCR 双阶段链路与快捷入口。
- 推理服务：业务场景、共享模型职责、模型制品注册状态。
- 在线体验：车牌/VIN 图片上传、真实推理请求、结构化 JSON 返回。
- AI 能力：车牌号识别、VIN 码识别等原子能力。
- 产品解决方案：车辆入场智能核验、二手车检测与估值辅助。
- 数字员工：车辆信息核验、车辆资料预审。
- API 接入：接口路径、请求字段和 curl 示例。

设计依据与视觉规范见 [DESIGN.md](DESIGN.md)，页面架构说明见 [docs/inference-console-design.md](docs/inference-console-design.md)。

## 车辆 OCR 能力接入

车牌号和 VIN 共用 yqtx-text，不创建专用车牌/VIN 模型。Serving 采用 RapidOCR ONNX 两阶段：

- 首读：PP-OCRv6 small det+rec + PP-OCRv4 mobile cls，use_det=True。
- 定向重读：config-plate.yaml 对应 PP-OCRv4 mobile rec，use_det=False。

开放平台网关转发到模型推理服务：

- POST /v1/vehicle/plate/recognize -> Serving POST /v1/ocr/plate
- POST /v1/vehicle/vin/recognize -> Serving POST /v1/ocr/vin

通过 SERVING_BASE_URL 配置 Serving 地址，默认 http://localhost:8001。

## 本地启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ai_capability_platform.main:app --host 0.0.0.0 --port 8000
```

## API

- GET /：Web 控制台
- GET /v1/catalog：资产目录
- GET /v1/catalog?kind=capability|solution|agent：按类型筛选
- POST /v1/vehicle/plate/recognize：车牌识别网关
- POST /v1/vehicle/vin/recognize：VIN 识别网关
- POST /v1/capabilities、GET /v1/capabilities：能力注册与查询

## 当前建设边界

模型注册中心、API Key 管理、租户配额、调用统计和数字员工执行引擎仍待建设。界面会明确展示待接入状态，不以演示数据冒充生产指标。在线体验仅在用户点击识别后上传图片。

