# 能力目录与产品门户

## 首批车辆能力

车牌与 VIN 对外统一使用 yqtx-text，不单独创建专用识别模型。平台目录中的两个能力通过本平台网关转发到 ai-model-serving。

- 车牌能力：POST /v1/vehicle/plate/recognize -> Serving POST /v1/ocr/plate
- VIN 能力：POST /v1/vehicle/vin/recognize -> Serving POST /v1/ocr/vin

## 模型职责

- 首读：RapidOCR ONNX，PP-OCRv6 small det+rec，PP-OCRv4 mobile cls。
- 重读：同一 yqtx-text，use_det=False，加载 config-plate.yaml 对应 PP-OCRv4 mobile rec。
- yqtx-seal 保持独立印章识别能力，不并入文本 OCR pipeline。

## 产品方案与数字员工

车辆入场智能核验、二手车检测与估值辅助是产品方案种子；车辆信息核验、车辆资料预审是数字员工场景种子。它们尚未接入流程编排或任务执行引擎。

## 网关配置

通过 SERVING_BASE_URL 配置推理服务地址，默认 http://localhost:8001。网关转发原始 JSON 请求与推理响应，不在开放平台重复实现 OCR 算法。
