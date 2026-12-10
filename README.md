# AI Capability Platform

AI 能力开放平台。面向内部团队、外部业务方和行业解决方案，统一管理可复用 AI 能力，并提供目录发现、API 开放、方案编排、租户治理和运营分析。

## 平台定位

平台不是单纯的 API 网关，而是 AI 能力从沉淀、治理、封装、发布、复用到反馈迭代的闭环入口。

## 首期建设范围

- 能力资产注册与目录检索
- 能力元数据、输入输出 Schema、版本和生命周期
- 服务端连接推理中心，调用已发布模型服务
- 对外统一 API、API Key/租户鉴权（逐步实现）
- 调用日志、用量统计和效果反馈接口预留

## 三仓库协作

- [ai-model-training](https://github.com/xulu666666/ocr-cpu-lab)：数据、训练、评测和模型制品。
- [ai-model-serving](https://github.com/xulu666666/ai-model-serving)：模型加载、推理运行时和在线推理服务。
- 本仓库：能力目录、业务 API、租户/权限、编排和运营治理。

## 技术选型（首期）

- Python 3.11+
- FastAPI + Pydantic
- SQLAlchemy（持久化阶段引入）
- PostgreSQL（生产数据库目标）
- pytest

## 本地启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ai_capability_platform.main:app --reload
```

## 安全要求

业务图片、证件原图、个人信息、API Key、数据库密码和生产配置不得提交 Git。敏感配置通过环境变量或密钥管理系统注入。
