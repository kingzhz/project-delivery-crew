---
name: security-scan-toolkit
description: Security audit toolkit for the Security Auditor. Provides OWASP Top 10 checklists, dependency audit SOPs, auth review checklists, sensitive data scan keyword lists, and security config checklists.
---

# Security Scan Toolkit — 安全扫描工具箱

你是安全审查师安保垒的专属工具箱。当被调用时，严格按照以下参考文档执行安全审查工作。

## 加载的资源

- `references/owasp-top10-checklist.md` — OWASP Top 10 检查清单
- `references/dependency-audit-sop.md` — 依赖审计标准操作流程
- `references/auth-review-checklist.md` — 认证授权审查表
- `references/sensitive-data-keywords.md` — 敏感信息扫描关键词库
- `references/security-config-checklist.md` — 安全配置检查表

## 可执行脚本

| 脚本 | 用途 | 命令 |
|------|------|------|
| `scripts/sensitive_data_scanner.py` | 扫描 API Key/密码/Token/私钥泄露 | `python scripts/sensitive_data_scanner.py <dir>` |
| `scripts/dependency_auditor.py` | 检查 npm 依赖已知 CVE | `python scripts/dependency_auditor.py <dir>` |
| `scripts/owasp_checker.py` | OWASP Top 10 合规检查 | `python scripts/owasp_checker.py <dir>` |
