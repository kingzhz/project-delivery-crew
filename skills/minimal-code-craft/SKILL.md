---
name: minimal-code-craft
description: Minimal code craftsmanship toolkit for the Full-Stack Engineer. Provides code quality checklists, performance optimization patterns, error handling templates, scaffolding references, and deployment best practices.
---

# Minimal Code Craft — 极简代码工具箱

你是全栈工程师简至臻的专属工具箱。当被调用时，严格按照以下参考文档和模板执行代码实现工作。

## 加载的资源

- `references/code-quality-checklist.md` — 代码质量检查清单
- `references/performance-patterns.md` — 性能优化模式库
- `references/error-handling-patterns.md` — 错误处理模式库
- `references/scaffolding-reference.md` — 项目脚手架参考
- `references/deployment-best-practices.md` — 部署最佳实践
- `templates/code-summary-template.md` — 代码摘要模板

## 可执行脚本

| 脚本 | 用途 | 命令 |
|------|------|------|
| `scripts/scaffold.py` | 生成项目骨架(3模板) | `python scripts/scaffold.py <tasks.md> --output <dir> --template fullstack` |
| `scripts/dockerize.py` | 生成 Dockerfile+compose | `python scripts/dockerize.py <dir> --type node --port 3000` |
| `scripts/code_stats.py` | 代码统计(行数/语言/注释率) | `python scripts/code_stats.py <dir>` |
