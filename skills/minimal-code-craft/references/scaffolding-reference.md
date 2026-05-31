# 项目脚手架参考

## React + Vite + TypeScript（前端 SPA）

```
project/
├── src/
│   ├── components/     # 可复用组件
│   │   ├── ui/         # 基础 UI 组件
│   │   └── layout/     # 布局组件
│   ├── hooks/          # 自定义 hooks
│   ├── pages/          # 页面组件
│   ├── services/       # API 调用
│   ├── stores/         # 状态管理
│   ├── types/          # TypeScript 类型
│   ├── utils/          # 工具函数
│   ├── App.tsx
│   └── main.tsx
├── public/             # 静态资源
├── index.html
├── vite.config.ts
├── tsconfig.json
└── package.json
```

## Node.js + Express/Fastify（后端 API）

```
project/
├── src/
│   ├── routes/         # 路由定义
│   ├── controllers/    # 请求处理
│   ├── services/       # 业务逻辑
│   ├── models/         # 数据模型
│   ├── middleware/     # 中间件
│   ├── utils/          # 工具函数
│   ├── types/          # TypeScript 类型
│   ├── config/         # 配置
│   └── index.ts        # 入口
├── prisma/             # 数据库 Schema
├── Dockerfile
├── docker-compose.yml
├── tsconfig.json
└── package.json
```

## 全栈项目（前后端分离）

```
project/
├── frontend/          # 前端项目
├── backend/           # 后端项目
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 关键配置文件

### package.json 关键字段
```json
{
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext .ts,.tsx",
    "typecheck": "tsc --noEmit"
  }
}
```

### tsconfig.json 关键配置
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitReturns": true,
    "forceConsistentCasingInFileNames": true
  }
}
```
