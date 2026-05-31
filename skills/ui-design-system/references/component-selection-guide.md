# 组件选型指南

## 按功能选组件

| 功能需求 | 推荐组件 | 替代方案 | 注意事项 |
|---------|---------|---------|---------|
| 输入文本 | Input | Textarea（多行） | 必带 label + placeholder + 错误态 |
| 选择单个选项 | Select | Radio Group（选项 ≤5 时） | 超过 10 项加搜索 |
| 选择多个选项 | Checkbox Group | Multi Select | 选项 ≤5 用 Checkbox |
| 开关状态 | Switch | Checkbox（需确认时） | 必须有即时反馈 |
| 日期选择 | DatePicker | Input（格式化） | 明确日期格式 |
| 文件上传 | Upload | Drag & Drop Zone | 显示进度+预览 |
| 数据展示 | Table | Card List（移动端） | 超 7 列考虑横向滚动 |
| 操作确认 | Modal Dialog | Popconfirm（轻量） | 危险操作必须二次确认 |
| 消息反馈 | Toast / Alert | Inline Message | 成功用 Toast，错误用 Alert |
| 导航 | Tabs / Breadcrumb | Stepper（流程类） | 层级 ≤3 |
| 加载状态 | Skeleton | Spinner | 优先 Skeleton（减少布局跳动） |
| 空状态 | Empty State | — | 必须有引导操作 |

## 组件状态清单

每个交互组件必须覆盖以下状态：

| 状态 | 适用组件 | 视觉表现 |
|------|---------|---------|
| Default | 所有 | 正常态 |
| Hover | 可点击 | 背景色加深/边框高亮 |
| Focus | 可输入/可点击 | 2px 蓝色外框 |
| Active/Pressed | 可点击 | 背景色再加深 |
| Disabled | 所有 | 50% 透明度 + 禁止光标 |
| Error | 输入类 | 红色边框 + 错误提示 |
| Loading | 异步操作 | Spinner + 禁用交互 |
