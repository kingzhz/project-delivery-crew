# 依赖图绘制规范

使用 Mermaid 语法绘制任务依赖图。

## 基本语法

```mermaid
graph TD
    T001[任务1: 需求确认] --> T002[任务2: 数据库设计]
    T002 --> T003[任务3: API开发]
    T002 --> T004[任务4: 前端页面]
    T003 --> T005[任务5: 前后端联调]
    T004 --> T005
    T005 --> T006[任务6: 测试]
```

## 节点样式规范

| 任务类型 | 样式 | Mermaid 语法 |
|---------|------|-------------|
| P0 任务 | 红色粗边框 | `T001[P0 任务名]:::critical` + `classDef critical stroke:#e74c3c,stroke-width:3px` |
| P1 任务 | 蓝色边框 | `T002[P1 任务名]:::important` + `classDef important stroke:#3498db,stroke-width:2px` |
| P2 任务 | 灰色虚线边框 | `T003[P2 任务名]:::optional` + `classDef optional stroke:#95a5a6,stroke-dasharray:5 5` |

## 关键路径标注

关键路径（最长依赖链）上的节点和边用醒目颜色标注：

```mermaid
graph TD
    T001:::critical -->|关键路径| T002:::critical
    T002:::critical -->|关键路径| T003:::critical
    T001 --> T004:::important

    classDef critical stroke:#e74c3c,stroke-width:3px
    classDef important stroke:#3498db,stroke-width:2px
    linkStyle 0,1 stroke:#e74c3c,stroke-width:3px
```

## 并行任务标注

可并行执行的任务放在同一层级，用 `&` 连接表示并行：

```mermaid
graph TD
    T001 --> T002 & T003
    T002 & T003 --> T004
```
