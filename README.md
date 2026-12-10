# AI Capability Platform

AI 能力开放平台。面向内部团队、外部业务方和行业解决方案，统一管理可复用 AI 能力，并提供目录发现、API 开放、方案编排、租户治理和运营分析。

## 产品门户

启动服务后访问 `http://localhost:8000/`，进入响应式 AI 能力门户，包含三个资产页签：

- **AI 能力**：查看车牌号识别、VIN 识别等原子能力及其 Serving 接口。
- **产品解决方案**：查看车辆入场核验、二手车检测与估值辅助等行业方案。
- **数字员工**：查看车辆信息核验、车辆资料预审等人机协同工作单元。

门户支持关键词搜索、类型筛选、标签浏览和资产详情弹层。首批目录为产品设计种子数据，展示状态为规划/设计阶段，不代表模型已上线。

## 首批车辆领域资产

- 车牌号智能识别 → Serving `POST /v1/ocr/plate`
- VIN 码智能识别 → Serving `POST /v1/ocr/vin`
- 车辆入场智能核验解决方案
- 二手车检测与估值辅助解决方案
- 车辆信息核验数字员工
- 车辆资料预审数字员工

详细设计见 [能力目录与产品门户](docs/product-catalog.md)。

## API

- `GET /`：产品门户页面
- `GET /health`
- `GET /v1/catalog`：获取全部资产
- `GET /v1/catalog?kind=capability|solution|agent`：按类型筛选
- `POST /v1/capabilities`、`GET /v1/capabilities`、`GET /v1/capabilities/{capability_id}`：能力注册与查询

## 本地启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ai_capability_platform.main:app --reload
```

## 三仓库协作

- [ai-model-training](https://github.com/xulu666666/ai-model-training)：数据、训练、评测和模型制品。
- [ai-model-serving](https://github.com/xulu666666/ai-model-serving)：模型加载、推理运行时和在线推理服务。
- 本仓库：能力目录、门户、业务 API、租户/权限、编排和运营治理。

## 安全要求

业务图片、证件原图、个人信息、API Key、数据库密码和生产配置不得提交 Git。敏感配置通过环境变量或密钥管理系统注入。
