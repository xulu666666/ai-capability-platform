# AI Capability Platform

AI 能力开放平台，提供 AI 能力目录、产品解决方案、数字员工资产门户，以及面向业务系统的统一 API 网关。

## 车辆 OCR 能力接入

车牌号和 VIN 共用 yqtx-text，不创建专用车牌/VIN 模型。Serving 采用 RapidOCR ONNX 两阶段：

- 首读：PP-OCRv6 small det+rec + PP-OCRv4 mobile cls，use_det=True。
- 定向重读：config-plate.yaml 对应 PP-OCRv4 mobile rec，use_det=False。

开放平台网关转发到模型推理服务：

- POST /v1/vehicle/plate/recognize -> Serving POST /v1/ocr/plate
- POST /v1/vehicle/vin/recognize -> Serving POST /v1/ocr/vin

通过 SERVING_BASE_URL 配置 Serving 地址，默认 http://localhost:8001。

## 产品门户

启动后访问 http://localhost:8000/。门户包含 AI 能力、产品解决方案、数字员工三个页签，支持搜索、筛选、标签和详情查看。首批车辆方案/数字员工为方案种子数据，尚未接入工作流执行引擎。

## 本地启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ai_capability_platform.main:app --host 0.0.0.0 --port 8000
```

## API

- GET /：产品门户
- GET /v1/catalog：资产目录
- GET /v1/catalog?kind=capability|solution|agent：按类型筛选
- POST /v1/vehicle/plate/recognize：车牌识别网关
- POST /v1/vehicle/vin/recognize：VIN 识别网关
- POST /v1/capabilities、GET /v1/capabilities：能力注册与查询

更多实现见 docs/product-catalog.md。
