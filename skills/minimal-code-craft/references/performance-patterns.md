# 性能优化模式库

## 数据获取

| 模式 | 适用场景 | 实现方式 |
|------|---------|---------|
| 分页加载 | 大数据列表 | 后端分页 + 前端虚拟滚动 |
| 无限滚动 | 社交流/动态 | Intersection Observer + 分页 API |
| 预加载 | 高概率访问的下一页 | `<link rel="prefetch">` 或提前 fetch |
| 懒加载 | 图片/组件 | Intersection Observer / dynamic import |
| 缓存策略 | 重复请求 | SWR / React Query stale-while-revalidate |
| 乐观更新 | 即时反馈 | 先更新 UI，后台同步，失败回滚 |

## 渲染优化

| 模式 | 适用场景 | 实现方式 |
|------|---------|---------|
| memo/ useMemo | 纯展示组件/昂贵计算 | React.memo + useMemo/useCallback |
| 虚拟列表 | >100 项的列表 | react-window / react-virtuoso |
| 代码分割 | 大型 SPA | React.lazy + Suspense |
| 防抖输入 | 搜索框/自动保存 | debounce 300ms |
| 批量更新 | 多个状态同时变化 | React 18 automatic batching |
| Web Worker | CPU 密集计算 | 主线程外包计算 |

## 数据库

| 模式 | 适用场景 | 实现方式 |
|------|---------|---------|
| 索引优化 | 慢查询 | EXPLAIN 分析 + 复合索引 |
| 批量操作 | 批量插入/更新 | INSERT ... VALUES (...), (...) |
| 连接池 | 高并发 | pg-pool / prisma connection pool |
| 读写分离 | 读多写少 | 主写从读 |
| 物化视图 | 复杂聚合查询 | 预计算 + 定时刷新 |

## 部署

| 模式 | 适用场景 | 实现方式 |
|------|---------|---------|
| CDN 静态资源 | 前端资源 | CloudFlare / Vercel Edge |
| Gzip/Brotli | 传输体积 | Nginx / CDN 开启 |
| 长缓存 | 不常变的资源 | content hash 文件名 + 1年 cache |
| 容器化 | 一致部署 | Docker multi-stage build |
