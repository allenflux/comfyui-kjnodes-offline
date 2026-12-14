# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Widget To String](#node-221) | `WidgetToString` | 3 / 3 | `STRING` |
| [TorchCompileControlNet](#node-222) | `TorchCompileControlNet` | 4 / 0 | `CONTROL_NET` |
| [TorchCompileModelAdvanced](#node-223) | `TorchCompileModelAdvanced` | 8 / 1 | `MODEL` |
| [TorchCompileModelFluxAdvancedV2](#node-224) | `TorchCompileModelFluxAdvancedV2` | 7 / 2 | `MODEL` |
| [TorchCompileModelWanVideoV2](#node-225) | `TorchCompileModelWanVideoV2` | 7 / 1 | `MODEL` |
| [TorchCompileVAE](#node-226) | `TorchCompileVAE` | 6 / 0 | `VAE` |
| [VAE Decode Loop KJ](#node-227) | `VAEDecodeLoopKJ` | 3 / 0 | `IMAGE` |
| [VAELoader KJ](#node-228) | `VAELoaderKJ` | 3 / 0 | `VAE` |
| [VAEMergeKJ](#node-229) | `VAEMergeKJ` | 3 / 0 | `VAE` |
| [Apply RifleXRoPE WanVideo](#node-230) | `ApplyRifleXRoPE_WanVideo` | 3 / 0 | `MODEL` |

<a name="node-221"></a>

### Widget To String

工作流标识 `WidgetToString`　·　菜单 `KJNodes/text`

![Widget To String · 接线图](art/node-221.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `id` | `INT` | 0 ～ 100000 |
| 必填 | `widget_name` | `STRING` | 文本 |
| 必填 | `return_all` | `BOOLEAN` | 布尔值 |
| 可选 | `any_input` | `*` | 通配类型 |
| 可选 | `node_title` | `STRING` | 文本 |
| 可选 | `allowed_float_decimals` | `INT` | 0 ～ 10 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-222"></a>

### TorchCompileControlNet

工作流标识 `TorchCompileControlNet`　·　菜单 `KJNodes/torchcompile`

![TorchCompileControlNet · 接线图](art/node-222.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet` | `CONTROL_NET` | 控制网络 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 输出 1 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-223"></a>

### TorchCompileModelAdvanced

工作流标识 `TorchCompileModelAdvanced`　·　菜单 `KJNodes/torchcompile`

![TorchCompileModelAdvanced · 接线图](art/node-223.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `COMBO` | 下拉选项 |
| 必填 | `compile_transformer_blocks_only` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 必填 | `debug_compile_keys` | `BOOLEAN` | 布尔值 |
| 可选 | `disable_dynamic_vram` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-224"></a>

### TorchCompileModelFluxAdvancedV2

工作流标识 `TorchCompileModelFluxAdvancedV2`　·　菜单 `KJNodes/torchcompile`

![TorchCompileModelFluxAdvancedV2 · 接线图](art/node-224.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `double_blocks` | `BOOLEAN` | 布尔值 |
| 必填 | `single_blocks` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 可选 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 可选 | `force_parameter_static_shapes` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-225"></a>

### TorchCompileModelWanVideoV2

工作流标识 `TorchCompileModelWanVideoV2`　·　菜单 `KJNodes/torchcompile`

![TorchCompileModelWanVideoV2 · 接线图](art/node-225.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `compile_transformer_blocks_only` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 可选 | `force_parameter_static_shapes` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-226"></a>

### TorchCompileVAE

工作流标识 `TorchCompileVAE`　·　菜单 `KJNodes/torchcompile`

![TorchCompileVAE · 接线图](art/node-226.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `compile_encoder` | `BOOLEAN` | 布尔值 |
| 必填 | `compile_decoder` | `BOOLEAN` | 布尔值 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-227"></a>

### VAE Decode Loop KJ

工作流标识 `VAEDecodeLoopKJ`　·　菜单 `KJNodes/vae`

![VAE Decode Loop KJ · 接线图](art/node-227.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `overlap_latent_frames` | `INT` | 2 ～ 8 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-228"></a>

### VAELoader KJ

工作流标识 `VAELoaderKJ`　·　菜单 `KJNodes/vae`

![VAELoader KJ · 接线图](art/node-228.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | `main_device` / `cpu` |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-229"></a>

### VAEMergeKJ

工作流标识 `VAEMergeKJ`　·　菜单 `KJNodes/vae`

![VAEMergeKJ · 接线图](art/node-229.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_1` | `VAE` | 图像编解码器 |
| 必填 | `vae_2` | `VAE` | 图像编解码器 |
| 必填 | `ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `vae` | `VAE` | 图像编解码器 |

<a name="node-230"></a>

### Apply RifleXRoPE WanVideo

工作流标识 `ApplyRifleXRoPE_WanVideo`　·　菜单 `KJNodes/wan`

![Apply RifleXRoPE WanVideo · 接线图](art/node-230.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `k` | `INT` | 1 ～ 100 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)
