# 依赖审计标准操作流程

## Step 1: 收集依赖清单

```bash
# Node.js 项目
npm audit --json > audit-report.json
npm ls --json > dependency-tree.json

# Python 项目
pip-audit --format json > audit-report.json
pip list --format=json > dependency-list.json
```

## Step 2: 扫描已知漏洞

| 工具 | 语言 | 命令 |
|------|------|------|
| npm audit | Node.js | `npm audit` |
| Snyk | 全语言 | `snyk test` |
| pip-audit | Python | `pip-audit` |
| cargo audit | Rust | `cargo audit` |
| Trivy | 容器 | `trivy image <image>` |

## Step 3: 漏洞分级

| CVSS 分数 | 等级 | 处理要求 |
|-----------|------|---------|
| 9.0-10.0 | P0-CRITICAL | 必须修复，项目禁止上线 |
| 7.0-8.9 | P1-HIGH | 应在上线前修复 |
| 4.0-6.9 | P2-MEDIUM | 建议修复，可延后 |
| 0.1-3.9 | P3-LOW | 记录，按需修复 |

## Step 4: 修复策略

| 策略 | 适用情况 |
|------|---------|
| 升级到安全版本 | 有修复版本时（首选） |
| 使用替代包 | 原包已弃用/无修复 |
| 接受风险 | 低危 + 无利用场景 + 用户确认 |
| 移除依赖 | 非必需的依赖 |

## Step 5: 许可证审查

| 许可证类型 | 风险 | 建议 |
|-----------|------|------|
| MIT / Apache-2.0 / BSD | 低 | 可用 |
| LGPL / MPL | 中 | 需评估链接方式 |
| GPL / AGPL | 高 | 传染性，需法务评估 |
| 未知/自定义 | 高 | 不用 |
