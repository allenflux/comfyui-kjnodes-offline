# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [While Loop Open](#node-261) | `_WhileLoopOpen` | 1 / 5 | `FLOW_CONTROL` · `*` |

<a name="node-261"></a>

### While Loop Open

工作流标识 `_WhileLoopOpen`　·　菜单 `looping`

```mermaid
flowchart LR
    N["While Loop Open"]
    A["condition · BOOLEAN"] -->|必填| N
    B["initial_value0 · *<br/>initial_value1 · *<br/>initial_value2 · *<br/>initial_value3 · *<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["FLOW_CONTROL<br/>value0 · *<br/>value1 · *<br/>value2 · *<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `condition` | `BOOLEAN` | 布尔值 |
| 可选 | `initial_value0` | `*` | 通配类型 |
| 可选 | `initial_value1` | `*` | 通配类型 |
| 可选 | `initial_value2` | `*` | 通配类型 |
| 可选 | `initial_value3` | `*` | 通配类型 |
| 可选 | `initial_value4` | `*` | 通配类型 |
| 输出 1 | `FLOW_CONTROL` | `FLOW_CONTROL` | — |
| 输出 2 | `value0` | `*` | 通配类型 |
| 输出 3 | `value1` | `*` | 通配类型 |
| 输出 4 | `value2` | `*` | 通配类型 |
| 输出 5 | `value3` | `*` | 通配类型 |
| 输出 6 | `value4` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)
