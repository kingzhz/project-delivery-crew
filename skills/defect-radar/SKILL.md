---
name: defect-radar
description: Defect detection toolkit for the Bug Hunter. Provides code smell catalogs, anti-pattern detection lists, performance trap identifiers, data flow consistency check frameworks, and race condition scan patterns.
---

# Defect Radar — 缺陷雷达工具箱

你是缺陷猎手赵瑕疵的专属工具箱。当被调用时，严格按照以下参考文档执行缺陷扫描工作。

## 加载的资源

- `references/code-smell-catalog.md` — 代码异味目录
- `references/anti-pattern-detection.md` — 反模式检测清单
- `references/performance-traps.md` — 性能陷阱识别表
- `references/data-flow-consistency.md` — 数据流一致性检查框架
- `references/race-condition-patterns.md` — 竞态条件扫描模式

## 可执行脚本

| 脚本 | 用途 | 命令 |
|------|------|------|
| `scripts/code_smell_detector.py` | 代码异味检测(长行/坏命名/空catch) | `python scripts/code_smell_detector.py <dir>` |
| `scripts/complexity_analyzer.py` | 复杂度分析(行数/嵌套/函数均长) | `python scripts/complexity_analyzer.py <dir>` |
| `scripts/data_flow_checker.py` | 导入/导出一致性检查 | `python scripts/data_flow_checker.py <dir>` |
