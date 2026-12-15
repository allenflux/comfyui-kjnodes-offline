# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-26.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [While Loop Open](#node-261) | `_WhileLoopOpen` | 1 / 5 | `FLOW_CONTROL` · `*` |

<a name="node-261"></a>

### While Loop Open

Workflow ID `_WhileLoopOpen` · Menu `looping`

![While Loop Open · wiring diagram](../docs-cn/art/node-261.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `condition` | `BOOLEAN` | Boolean |
| Optional | `initial_value0` | `*` | Wildcard |
| Optional | `initial_value1` | `*` | Wildcard |
| Optional | `initial_value2` | `*` | Wildcard |
| Optional | `initial_value3` | `*` | Wildcard |
| Optional | `initial_value4` | `*` | Wildcard |
| Output 1 | `FLOW_CONTROL` | `FLOW_CONTROL` | — |
| Output 2 | `value0` | `*` | Wildcard |
| Output 3 | `value1` | `*` | Wildcard |
| Output 4 | `value2` | `*` | Wildcard |
| Output 5 | `value3` | `*` | Wildcard |
| Output 6 | `value4` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-26.md)
