# 能力元数据契约（初版）

每项能力至少登记：
- capability_id：全局稳定标识
- name / description：名称与说明
- category：能力分类，如 OCR、文档理解、视觉检测
- version：能力版本
- task：任务标识
- endpoint：Serving 服务引用，不暴露内部模型路径
- input_schema / output_schema：请求与响应 JSON Schema
- status：draft、testing、published、deprecated、disabled
- owner：维护团队/责任人
- tags：场景与行业标签
- sla：超时、可用性等服务目标（后续细化）

能力版本发布后应保持契约兼容；破坏性变更必须升级主版本。
