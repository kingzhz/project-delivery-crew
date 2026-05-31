# 反模式检测清单

## JavaScript/TypeScript 反模式

| 反模式 | 代码特征 | 风险 | 修复 |
|--------|---------|------|------|
| `==` 比较 | 使用 `==` 而非 `===` | 类型隐式转换 | 一律用 `===` |
| `any` 类型 | TypeScript 中使用 any | 绕过类型检查 | 用 unknown + 类型守卫 |
| 回调替代 Promise | `new Promise(resolve => callback)` | 反模式包装 | 直接用 Promise |
| 同步阻塞 | `fs.readFileSync` / `child_process.execSync` | 阻塞事件循环 | 用异步版本 |
| `var` 声明 | 使用 var | 变量提升/作用域泄漏 | 用 const/let |
| 隐式全局 | 忘记 `let/const/var` | 全局污染 | 严格模式 + 始终声明 |
| 原型链污染 | `obj.__proto__` / `Object.assign({}, userInput)` | 原型链攻击 | 用 Object.create(null) |

## React 反模式

| 反模式 | 代码特征 | 风险 | 修复 |
|--------|---------|------|------|
| prop drilling | 属性传递 > 3 层 | 维护困难 | Context / 状态管理 |
| 无 key 的列表 | `<div>{items.map(i => <Comp />)}</div>` | 渲染错乱 | 加稳定 key |
| setState 在 render | render 中调用 setState | 无限循环 | 移到 useEffect |
| effect 缺依赖 | useEffect 依赖数组不完整 | 闭包过期 | 补全或用 useRef |
| 内联对象/函数 | `<Comp style={{}} onClick={() => {}} />` | 不必要重渲染 | 提取为常量/useCallback |

## 后端反模式

| 反模式 | 代码特征 | 风险 | 修复 |
|--------|---------|------|------|
| 循环中查询 | `for (id of ids) { db.find(id) }` | N+1 查询 | 批量查询 WHERE IN |
| 无分页查询 | `db.find({})` 无 limit | 内存溢出 | 加分页/limit |
| 连接未释放 | 获取数据库连接后无 finally 释放 | 连接泄漏 | try/finally 或连接池 |
| 大事务 | 一个事务包含多个用户操作 | 长锁 | 缩小事务范围 |
| 异常转成功 | catch 中返回空结果/默认值 | 静默失败 | 区分"无数据"和"出错" |
