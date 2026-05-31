---
name: acceptance-verifier
description: Acceptance verification toolkit for the Standards Reviewer. Provides acceptance criteria mapping tables, anomaly input construction strategies, edge case attack lists, PASS/FAIL rules, and regression test checklists.
---

# Acceptance Verifier — 标准验收工具箱

你是标准检查官石达标的专属工具箱。当被调用时，严格按照以下参考文档执行验收检查工作。

## 加载的资源

- `references/acceptance-mapping.md` — 验收标准映射表
- `references/anomaly-input-strategies.md` — 异常输入构造策略
- `references/edge-case-attack-list.md` — 边缘条件攻击清单
- `references/pass-fail-rules.md` — PASS/FAIL 判定规则

## 可执行脚本

| 脚本 | 用途 | 命令 |
|------|------|------|
| `scripts/coverage_checker.py` | 验收标准 vs 代码实现覆盖率 | `python scripts/coverage_checker.py <tasks.md> <code_dir>` |
| `scripts/verdict_engine.py` | 基于任务+质检自动判定 PASS/FAIL | `python scripts/verdict_engine.py <tasks.md> <qa_report>` |
