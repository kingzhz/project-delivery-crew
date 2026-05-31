# 代码质量检查清单

代码完成后的自检清单，必须全部通过才能声明"自查通过"。

## 命名

- [ ] 变量名准确反映含义（不用 temp/data/info 等泛词）
- [ ] 函数名是动词短语（getUserById / validateInput / calculateTotal）
- [ ] 布尔变量用 is/has/should/can 前缀（isVisible / hasPermission）
- [ ] 常量全大写下划线（MAX_RETRY_COUNT）
- [ ] 无拼音命名

## 结构

- [ ] 每个函数 ≤ 50 行（超了就拆）
- [ ] 每个文件 ≤ 300 行（超了就拆模块）
- [ ] 函数参数 ≤ 4 个（超了用对象封装）
- [ ] 嵌套 ≤ 3 层（超了用 early return）
- [ ] 无重复代码（DRY，但不过度抽象）

## 类型安全

- [ ] TypeScript 项目无 any（确有必要用 unknown + 类型守卫）
- [ ] 函数返回类型明确声明
- [ ] 枚举值用 const enum 或 union type
- [ ] API 响应类型用 zod/joi 验证

## 错误处理

- [ ] 所有 async 函数有 try/catch 或 .catch()
- [ ] 不吞异常（空 catch 块必须有注释说明原因）
- [ ] 不返回 null/undefined 作为"没有结果"的信号（用 Result<T, E> 或空数组）
- [ ] 错误信息对开发者可诊断、对用户可理解

## 安全

- [ ] 所有用户输入经过验证和清理
- [ ] SQL 查询使用参数化（不拼接字符串）
- [ ] 敏感数据不硬编码（用环境变量）
- [ ] 文件操作验证路径（防路径遍历）

## 性能

- [ ] 无 N+1 查询（循环内无数据库调用）
- [ ] 大列表使用分页或虚拟滚动
- [ ] 事件监听器在组件销毁时移除
- [ ] 防抖/节流高频事件

## 整洁

- [ ] 无 console.log（用 logger）
- [ ] 无无用 import
- [ ] 无被注释掉的代码（用 git 历史）
- [ ] 无 TODO/FIXME（要么修要么创建 issue）
