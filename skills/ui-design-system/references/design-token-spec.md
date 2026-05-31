# 设计 Token 规范

## 命名规范

```
{category}.{property}.{variant}.{state}
```

示例：
- `color.primary.500` — 主色中间调
- `spacing.md` — 中等间距
- `radius.lg` — 大圆角
- `font.size.heading.2` — 二级标题字号

## 核心 Token 定义

### 间距（Spacing）

| Token | 值 | 用途 |
|-------|-----|------|
| spacing.xs | 4px | 图标与文字间距 |
| spacing.sm | 8px | 紧凑内间距 |
| spacing.md | 16px | 标准内间距 |
| spacing.lg | 24px | 组件间距 |
| spacing.xl | 32px | 区块间距 |
| spacing.2xl | 48px | 页面区块间距 |

### 圆角（Border Radius）

| Token | 值 | 用途 |
|-------|-----|------|
| radius.sm | 4px | 小按钮、Tag |
| radius.md | 8px | 按钮、输入框 |
| radius.lg | 12px | 卡片 |
| radius.xl | 16px | 弹窗 |
| radius.full | 9999px | 胶囊按钮、头像 |

### 字体（Typography）

| Token | 值 | 用途 |
|-------|-----|------|
| font.size.xs | 12px | 辅助文本 |
| font.size.sm | 14px | 正文（紧凑） |
| font.size.base | 16px | 正文 |
| font.size.lg | 18px | 小标题 |
| font.size.xl | 20px | 三级标题 |
| font.size.2xl | 24px | 二级标题 |
| font.size.3xl | 28px | 一级标题 |
| font.weight.normal | 400 | 正文 |
| font.weight.medium | 500 | 强调 |
| font.weight.bold | 700 | 标题 |
| font.lineHeight.tight | 1.25 | 标题 |
| font.lineHeight.normal | 1.5 | 正文 |

### 阴影（Shadow）

| Token | 值 | 用途 |
|-------|-----|------|
| shadow.sm | 0 1px 2px rgba(0,0,0,0.05) | 微浮起 |
| shadow.md | 0 4px 6px rgba(0,0,0,0.07) | 卡片 |
| shadow.lg | 0 10px 15px rgba(0,0,0,0.1) | 弹窗 |
| shadow.xl | 0 20px 25px rgba(0,0,0,0.15) | 浮层 |

### 动效（Motion）

| Token | 值 | 用途 |
|-------|-----|------|
| duration.fast | 150ms | 微交互（hover/press） |
| duration.normal | 250ms | 状态切换 |
| duration.slow | 350ms | 页面切换 |
| easing.default | ease-in-out | 默认缓动 |
| easing.enter | cubic-bezier(0,0,0.2,1) | 进入 |
| easing.exit | cubic-bezier(0.4,0,1,1) | 退出 |
