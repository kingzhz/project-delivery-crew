# 部署最佳实践

## Dockerfile 模板（Node.js）

```dockerfile
# Build stage
FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Production stage
FROM node:22-alpine
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./
ENV NODE_ENV=production
EXPOSE 3000
CMD ["node", "dist/index.js"]
```

## docker-compose.yml 模板

```yaml
version: "3.8"
services:
  app:
    build: .
    ports:
      - "${PORT:-3000}:3000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - NODE_ENV=production
    depends_on:
      - db
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  pgdata:
```

## 环境变量模板（.env.example）

```bash
# 应用
PORT=3000
NODE_ENV=development

# 数据库
DATABASE_URL=postgresql://user:password@localhost:5432/mydb
DB_NAME=mydb
DB_USER=user
DB_PASSWORD=password

# 认证
JWT_SECRET=your-secret-key-here
JWT_EXPIRES_IN=7d

# 第三方（如需要）
# OPENAI_API_KEY=
```

## 部署就绪检查清单

- [ ] `npm run build` 成功
- [ ] `docker compose up` 能正常启动
- [ ] 健康检查端点 `/health` 返回 200
- [ ] 所有必需的环境变量已在 .env.example 中列出
- [ ] 数据库迁移/初始化脚本可执行
- [ ] 日志输出到 stdout（Docker 最佳实践）
- [ ] 非 root 用户运行（Dockerfile 中添加 USER node）
