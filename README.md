# 项目交付团（Project Delivery Crew）

> 🔥 WorkBuddy 专家团 — 从需求到交付的全流程 AI 软件开发团队

[![Expert Type](https://img.shields.io/badge/类型-Team_专家团-blue)](https://codebuddy.cn/work)
[![Members](https://img.shields.io/badge/成员-9人-brightgreen)]()
[![Skills](https://img.shields.io/badge/Skills-8个-purple)]()
[![Scripts](https://img.shields.io/badge/Scripts-11个-orange)]()

## 📖 简介

你的 AI 软件外包团队。9 位专业角色，覆盖**需求分析 → 任务分解 → UI设计 → 开发实现 → 安全审查 → 缺陷扫描 → 标准验收 → 交付**全链路。你只管下指令，团队自动分工协作，最终交付可上线的软件产品。

## 🎯 核心亮点

- **9 人团队**：项目总监 + 8 位专业角色，每人有专属姓名、人设和技能
- **3 条工作流**：完整通道 / 轻量通道 / BugFix 通道，智能匹配项目复杂度
- **8 个专属 Skill**：每个成员装备专用知识库（references + templates）
- **11 个可执行脚本**：安全扫描、代码异味检测、复杂度分析、Docker 生成、脚手架
- **2 个全局 CLI**：交付报告生成器 + 工作流编排器

## 👥 团队成员

| 角色 | 花名 | Agent ID | 专属 Skill |
|------|------|----------|-----------|
| 🎯 项目总监 | 项总控（Xiang） | `project-delivery-crew-team-lead` | — |
| 📋 方案经理 | 闻必清（Wen） | `delivery-solution-manager` | `prd-crafting` |
| 🧩 任务分解师 | 柴分明（Chai） | `delivery-task-decomposer` | `task-atomizer` |
| 🎨 UI设计顾问 | 梁悦目（Liang） | `delivery-ui-designer` | `ui-design-system` |
| ⚡ 全栈工程师 | 简至臻（Jian） | `delivery-fullstack-engineer` | `minimal-code-craft` |
| 🔒 安全审查师 | 安保垒（An） | `delivery-security-auditor` | `security-scan-toolkit` |
| ✅ 标准检查官 | 石达标（Shi） | `delivery-standards-reviewer` | `acceptance-verifier` |
| 🐛 缺陷猎手 | 赵瑕疵（Zhao） | `delivery-bug-hunter` | `defect-radar` |
| 🚢 交付验收官 | 严过关（Yan） | `delivery-delivery-inspector` | `delivery-checklist` |

## 🔄 工作流

```
完整通道: 需求 → 任务分解 → [UI设计] → 代码实现 → 并行质检 → 修复循环 → 部署就绪 → 验收
轻量通道: 精选PRD → [UI快速建议] → 实现 → 快速质检 → 轻量验收
BugFix通道: 定位修复 → 回归验证 → 确认交付
```

## 🛠️ 可执行脚本

| Skill | 脚本 | 功能 |
|-------|------|------|
| security-scan-toolkit | `sensitive_data_scanner.py` | API Key/密码/Token 泄露扫描 |
| security-scan-toolkit | `dependency_auditor.py` | npm 依赖 CVE 审计 |
| security-scan-toolkit | `owasp_checker.py` | OWASP Top 10 合规检查 |
| defect-radar | `code_smell_detector.py` | 代码异味检测 |
| defect-radar | `complexity_analyzer.py` | 复杂度分析 |
| defect-radar | `data_flow_checker.py` | 导入/导出一致性检查 |
| minimal-code-craft | `scaffold.py` | 项目骨架生成 |
| minimal-code-craft | `dockerize.py` | Docker 配置生成 |
| minimal-code-craft | `code_stats.py` | 代码统计 |
| acceptance-verifier | `coverage_checker.py` | 验收覆盖率检查 |
| acceptance-verifier | `verdict_engine.py` | PASS/FAIL 判定 |

## 🚀 安装

### 方式一：官方市场（推荐）

在 WorkBuddy 专家中心搜索 **「项目交付团」**，一键安装。

### 方式二：手动安装

```bash
# 1. 下载本仓库
git clone https://github.com/kingzhz/project-delivery-crew.git

# 2. 复制到专家目录
cp -r project-delivery-crew ~/.workbuddy/plugins/marketplaces/my-experts/plugins/

# 3. 在 WorkBuddy 中运行注册
# 对我说：「注册 project-delivery-crew 专家」
```

## 📁 目录结构

```
project-delivery-crew/
├── agents/          # 9 个 Agent 角色定义
├── skills/          # 8 个专属 Skill
│   ├── prd-crafting/         # 方案经理工具箱
│   ├── task-atomizer/        # 任务分解工具箱
│   ├── ui-design-system/     # UI 设计工具箱
│   ├── minimal-code-craft/   # 全栈工程师工具箱
│   ├── security-scan-toolkit/# 安全审查工具箱
│   ├── acceptance-verifier/  # 标准检查工具箱
│   ├── defect-radar/         # 缺陷猎手工具箱
│   └── delivery-checklist/   # 交付验收工具箱
├── bin/             # 全局 CLI 工具
├── avatars/         # 成员头像
├── plugin.json      # 插件配置
└── settings.json    # 运行时配置
```

## 📄 许可

MIT License

---

**Made with ❤️ for WorkBuddy Community**
