from fastapi import APIRouter, Query

router = APIRouter(prefix="/catalog", tags=["catalog"])

CATALOG = [
    {
        "id": "cap-vehicle-plate-ocr", "kind": "capability", "name": "车牌号智能识别",
        "eyebrow": "视觉识别 · OCR", "description": "统一 yqtx-text 双阶段识别：首读检测识别，文本行矫正后 rec-only 定向重读。",
        "tags": ["车牌识别", "OCR", "车辆", "yqtx-text"], "status": "接口已接入 · 待配置原始权重",
        "endpoint": "/v1/vehicle/plate/recognize", "serving_endpoint": "/v1/ocr/plate",
        "serving_scene": "vehicle_plate", "model": "yqtx-text",
        "features": ["PP-OCRv6 small 首读", "文本行透视矫正", "PP-OCRv4 mobile rec-only 重读", "车牌规则校验"],
        "metrics": [{"label": "输出", "value": "Top-5 候选"}, {"label": "模型", "value": "yqtx-text"}],
    },
    {
        "id": "cap-vehicle-vin-ocr", "kind": "capability", "name": "VIN 码智能识别",
        "eyebrow": "视觉识别 · OCR", "description": "统一 yqtx-text 双阶段识别，支持 VIN 文本行首读、定向重读及 17 位/校验位校验。",
        "tags": ["VIN识别", "OCR", "车辆", "yqtx-text"], "status": "接口已接入 · 待配置原始权重",
        "endpoint": "/v1/vehicle/vin/recognize", "serving_endpoint": "/v1/ocr/vin",
        "serving_scene": "vehicle_vin", "model": "yqtx-text",
        "features": ["PP-OCRv6 small 首读", "文本行透视矫正", "PP-OCRv4 mobile rec-only 重读", "17 位与校验位校验"],
        "metrics": [{"label": "输出", "value": "17 位候选"}, {"label": "模型", "value": "yqtx-text"}],
    },
    {
        "id": "sol-vehicle-intake", "kind": "solution", "name": "车辆入场智能核验",
        "eyebrow": "产品解决方案 · 汽车服务", "description": "组合车牌、VIN 与证件 OCR，形成车辆身份采集、交叉核验和异常复核流程。",
        "tags": ["车辆入场", "汽车服务", "身份核验"], "status": "方案设计",
        "features": ["车牌自动采集", "VIN 交叉核验", "异常任务分流", "业务系统集成"],
        "metrics": [{"label": "组合能力", "value": "车牌 + VIN + OCR"}, {"label": "交付形态", "value": "API / 工作流"}],
    },
    {
        "id": "sol-vehicle-inspection", "kind": "solution", "name": "二手车检测与估值辅助",
        "eyebrow": "产品解决方案 · 二手车", "description": "通过车辆身份信息采集，为检测、估值、库存和交易环节提供结构化车辆信息。",
        "tags": ["二手车", "车辆检测", "估值辅助"], "status": "方案设计",
        "features": ["车辆身份采集", "多源信息关联", "人工复核", "检测报告数据入口"],
        "metrics": [{"label": "核心输入", "value": "车牌 / VIN"}, {"label": "目标用户", "value": "检测与交易团队"}],
    },
    {
        "id": "agent-vehicle-inspector", "kind": "agent", "name": "车辆信息核验数字员工",
        "eyebrow": "数字员工 · 车辆业务", "description": "接收车辆照片与业务任务，调用车牌/VIN识别能力，整理核验结果并将异常项交由人工确认。",
        "tags": ["车辆核验", "任务执行", "人机协同"], "status": "概念设计",
        "features": ["任务接收与拆解", "多能力调用", "结果摘要", "异常转人工"],
        "metrics": [{"label": "工作模式", "value": "人机协同"}, {"label": "权限", "value": "按租户授权"}],
    },
    {
        "id": "agent-document-review", "kind": "agent", "name": "车辆资料预审数字员工",
        "eyebrow": "数字员工 · 文档处理", "description": "协助整理车辆资料、检查字段完整性与一致性，生成待复核清单，不替代最终业务审批。",
        "tags": ["资料预审", "文档理解", "人机协同"], "status": "概念设计",
        "features": ["资料分类", "字段完整性检查", "跨材料一致性提示", "复核清单"],
        "metrics": [{"label": "工作模式", "value": "辅助审核"}, {"label": "风险控制", "value": "人工最终确认"}],
    },
]


@router.get("")
def list_catalog(kind: str | None = Query(default=None, pattern="^(capability|solution|agent)$")):
    items = CATALOG if kind is None else [item for item in CATALOG if item["kind"] == kind]
    return {"items": items, "total": len(items)}
