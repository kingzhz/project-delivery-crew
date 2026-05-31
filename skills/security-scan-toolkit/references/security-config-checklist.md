# 安全配置检查表

## HTTP 安全头

| Header | 推荐值 | 作用 |
|--------|-------|------|
| Content-Security-Policy | `default-src 'self'; script-src 'self'` | 防 XSS |
| X-Content-Type-Options | `nosniff` | 防 MIME 嗅探 |
| X-Frame-Options | `DENY` | 防点击劫持 |
| X-XSS-Protection | `0`（现代浏览器已弃用，用 CSP） | — |
| Strict-Transport-Security | `max-age=31536000; includeSubDomains` | 强制 HTTPS |
| Referrer-Policy | `strict-origin-when-cross-origin` | 控制来源信息 |
| Permissions-Policy | `camera=(), microphone=(), geolocation=()` | 限制浏览器 API |

## Cookie 安全

| 属性 | 值 | 作用 |
|------|-----|------|
| Secure | true | 仅 HTTPS 传输 |
| HttpOnly | true | JS 无法访问 |
| SameSite | Strict / Lax | 防 CSRF |
| Path | 最小范围 | 减少暴露 |
| Domain | 不设置 | 避免子域共享 |

## Docker 安全

| 检查项 | 标准 |
|--------|------|
| 基础镜像 | 使用 alpine/slim 版本 |
| 运行用户 | 非 root（USER node / USER app） |
| 暴露端口 | 仅必要端口 |
| 环境变量 | 敏感值通过运行时传入，不写入镜像 |
| 健康检查 | 有 HEALTHCHECK 指令 |
| 镜像大小 | < 200MB（multi-stage build） |

## CI/CD 安全

| 检查项 | 标准 |
|--------|------|
| 密钥管理 | 使用 CI 平台的 Secrets 功能 |
| 分支保护 | main 分支需 PR + review |
| 依赖锁定 | lock 文件已提交 |
| 扫描集成 | CI 中运行 npm audit / Snyk |
| 部署权限 | 仅特定角色可触发生产部署 |
