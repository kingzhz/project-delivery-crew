# 敏感信息扫描关键词库

## 高危关键词（出现则 P0/P1）

```
# 密钥/Token
password
passwd
secret
api_key
apikey
access_token
refresh_token
private_key
secret_key
encryption_key
jwt_secret
session_secret

# 数据库连接串
connection_string
database_url
db_password
mongodb_uri
postgres://

# 云服务凭证
aws_access_key
aws_secret_key
aws_session_token
azure_connection_string
gcp_service_account

# 第三方服务
stripe_secret
sendgrid_api_key
twilio_auth_token
slack_webhook
github_token
```

## 中危关键词（出现则 P2）

```
# 可能的硬编码
admin
root
localhost
0.0.0.0
127.0.0.1

# 调试信息
debug
trace
verbose
console.log
print(

# 不安全的协议
http://  # 应使用 https://
ftp://
telnet://
```

## 扫描范围

| 位置 | 检查内容 |
|------|---------|
| 源代码 | 上述关键词 |
| 配置文件 | .env / config.* / settings.* |
| 前端代码 | 暴露的后端 URL、API Key |
| 日志输出 | 打印的敏感数据 |
| Git 历史 | 曾提交的密钥/密码 |
| Docker 镜像 | 环境变量中的明文密钥 |
| .gitignore | 确认 .env 在忽略列表 |
