# AI 推理能力平台 Web 系统

## 设计来源
参考 VoltAgent/awesome-design-md 中 Cohere 的企业 AI 产品布局与 Replicate 的模型开发者体验，二次设计为暖白画布、深松绿主色、深色推理结果区、技术信息等宽字体。详细设计令牌见仓库根目录 DESIGN.md。

## 页面
- 工作台：服务状态、资产状态、车辆 OCR 双阶段链路和快捷入口。
- 推理服务：场景、共享模型职责、权重注册状态。
- 在线体验：图片上传、车牌/VIN 切换、真实网关请求和 JSON 结果。
- AI 能力：原子能力目录。
- 产品解决方案：业务能力组合。
- 数字员工：岗位任务及人机协同边界。
- API 接入：请求路径、字段和调用示例。

## 实现
沿用 FastAPI 静态托管和原生 HTML/CSS/JavaScript，不增加前端构建依赖。目录从 GET /v1/catalog 获取。在线体验通过 POST /v1/vehicle/plate/recognize 与 POST /v1/vehicle/vin/recognize 发起真实请求。

## 真实性和隐私
模型制品注册、API Key 管理、调用统计、数字员工执行引擎尚未完成，界面明确显示待建设。只有用户主动点击识别才上传图片，不在浏览器持久化图片或识别结果。
