# 四大设计系统速查

## Apple Human Interface Guidelines (HIG)

| 维度 | 核心原则 | 关键参数 |
|------|---------|---------|
| 间距 | 8pt 栅格系统 | 内间距 16pt，组间距 24pt，区块间距 32pt |
| 圆角 | 大圆角为主 | 按钮 8pt，卡片 12pt，弹窗 16pt，全屏模态 20pt |
| 字体 | SF Pro | 标题 28/22/17pt，正文 17/15pt，辅助 13/12pt |
| 颜色 | 语义化颜色系统 | 支持自动深色模式，使用 system colors |
| 动效 | 弹性动画 | spring(duration: 0.35, bounce: 0.1) |
| 导航 | Tab Bar / NavigationStack | 底部 Tab ≤5 个，层级 ≤3 层 |

## Google Material Design 3 (Material You)

| 维度 | 核心原则 | 关键参数 |
|------|---------|---------|
| 间距 | 4dp 基础栅格 | 组件内 8/12dp，组件间 16/24dp |
| 圆角 | 动态圆角 | S: 8dp, M: 12dp, L: 16dp, XL: 28dp |
| 字体 | Roboto / 产品字体 | Display 57/45/36pt, Headline 32/28/24/22pt |
| 颜色 | 动态取色 | 从壁纸生成 color scheme，seed color 机制 |
| 动效 | 强调运动 | duration: 300/500ms, easing: emphasize |
| 导航 | Navigation Bar / Rail | 底部 ≤5, 侧边 6+ |

## Microsoft Fluent Design 2

| 维度 | 核心原则 | 关键参数 |
|------|---------|---------|
| 间距 | 4px 栅格 | 小组件内 4px，组件间 12/16px |
| 圆角 | 微圆角 | 按钮 4px，卡片 8px，弹窗 8px |
| 字体 | Segoe UI Variable | 标题 28/20pt，正文 14/12pt |
| 颜色 | 品牌色+中性色 | 主题色 #0078D4，背景 #FAFAFA/#1C1C1C |
| 动效 | 微妙缓动 | 200-500ms, ease-out |
| 导航 | 左侧导航 | 顶栏 + 左侧栏组合 |

## OpenAI 极简风格

| 维度 | 核心原则 | 关键参数 |
|------|---------|---------|
| 间距 | 大量留白 | 内间距 20/24px，区块间距 40/48px |
| 圆角 | 中等圆角 | 按钮 8px，卡片 12px，输入框 8px |
| 字体 | Söhne / Inter | 标题 24/18pt，正文 15/14pt |
| 颜色 | 极简黑白+品牌色 | 主背景 #FFFFFF/#343541，品牌色 #10A37F |
| 动效 | 克制 | 150-300ms, ease-in-out |
| 导航 | 极简侧边栏 | 侧边栏可折叠 |

## 选择指南

| 项目气质 | 推荐系统 |
|---------|---------|
| 专业工具/企业应用 | Fluent 2 |
| 消费者应用/移动优先 | Material 3 / Apple HIG |
| AI/科技感 | OpenAI 极简 |
| 高端/精致 | Apple HIG |
| 通用/中性 | OpenAI 极简 |
