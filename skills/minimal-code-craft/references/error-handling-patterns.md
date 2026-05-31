# 错误处理模式库

## 后端错误处理

### 统一错误响应格式
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "用户可读的错误描述",
    "details": [
      { "field": "email", "message": "邮箱格式不正确" }
    ]
  }
}
```

### 错误分类

| 类型 | HTTP 状态码 | 处理方式 |
|------|-----------|---------|
| 验证错误 | 400 | 返回具体字段错误 |
| 认证失败 | 401 | 返回登录提示 |
| 权限不足 | 403 | 返回无权限提示 |
| 资源不存在 | 404 | 返回未找到提示 |
| 冲突 | 409 | 返回冲突原因（如重复创建） |
| 速率限制 | 429 | 返回 Retry-After 头 |
| 服务器错误 | 500 | 记录日志，返回通用错误 |

### 错误处理模板（Node.js）

```typescript
class AppError extends Error {
  constructor(
    public code: string,
    public statusCode: number,
    message: string,
    public details?: Record<string, string>[]
  ) {
    super(message);
  }
}

// 全局错误中间件
function errorHandler(err: Error, req: Request, res: Response, _next: NextFunction) {
  if (err instanceof AppError) {
    return res.status(err.statusCode).json({ error: { code: err.code, message: err.message, details: err.details } });
  }
  logger.error('Unhandled error', err);
  res.status(500).json({ error: { code: 'INTERNAL_ERROR', message: '服务器内部错误' } });
}
```

## 前端错误处理

### API 调用模式
```typescript
async function apiCall<T>(url: string, options?: RequestInit): Promise<T> {
  const response = await fetch(url, options);
  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: { message: '网络错误' } }));
    throw new AppError(error.error.code, response.status, error.error.message);
  }
  return response.json();
}
```

### 错误展示策略

| 场景 | 展示方式 | 持续时间 |
|------|---------|---------|
| 表单验证错误 | 字段下方红色文字 | 持续到修正 |
| 操作失败 | Toast + 重试按钮 | 5s 或手动关闭 |
| 页面加载失败 | 全屏错误页 + 重试按钮 | 持续 |
| 网络断开 | 顶部横幅 + 自动重连 | 持续到恢复 |
| 401 认证过期 | 跳转登录页 | 立即 |

### 边界组件

```typescript
// React Error Boundary
class ErrorBoundary extends React.Component {
  state = { hasError: false, error: null };
  static getDerivedStateFromError(error) { return { hasError: true, error }; }
  render() {
    if (this.state.hasError) {
      return <ErrorFallback error={this.state.error} onRetry={() => this.setState({ hasError: false })} />;
    }
    return this.props.children;
  }
}
```
