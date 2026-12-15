# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `WidgetToString` · Menu `KJNodes/text`

![Widget To String · wiring diagram](../docs-cn/art/node-221.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `id` | `INT` | 0 to 100000 |
| Required | `widget_name` | `STRING` | Text |
| Required | `return_all` | `BOOLEAN` | Boolean |
| Optional | `any_input` | `*` | Wildcard |
| Optional | `node_title` | `STRING` | Text |
| Optional | `allowed_float_decimals` | `INT` | 0 to 10 |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-222"></a>

### TorchCompileControlNet

Workflow ID `TorchCompileControlNet` · Menu `KJNodes/torchcompile`

![TorchCompileControlNet · wiring diagram](../docs-cn/art/node-222.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet` | `CONTROL_NET` | ControlNet |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Output 1 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-223"></a>

### TorchCompileModelAdvanced

Workflow ID `TorchCompileModelAdvanced` · Menu `KJNodes/torchcompile`

![TorchCompileModelAdvanced · wiring diagram](../docs-cn/art/node-223.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `COMBO` | Dropdown |
| Required | `compile_transformer_blocks_only` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Required | `debug_compile_keys` | `BOOLEAN` | Boolean |
| Optional | `disable_dynamic_vram` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-224"></a>

### TorchCompileModelFluxAdvancedV2

Workflow ID `TorchCompileModelFluxAdvancedV2` · Menu `KJNodes/torchcompile`

![TorchCompileModelFluxAdvancedV2 · wiring diagram](../docs-cn/art/node-224.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `double_blocks` | `BOOLEAN` | Boolean |
| Required | `single_blocks` | `BOOLEAN` | Boolean |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Optional | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Optional | `force_parameter_static_shapes` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-225"></a>

### TorchCompileModelWanVideoV2

Workflow ID `TorchCompileModelWanVideoV2` · Menu `KJNodes/torchcompile`

![TorchCompileModelWanVideoV2 · wiring diagram](../docs-cn/art/node-225.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `compile_transformer_blocks_only` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Optional | `force_parameter_static_shapes` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-226"></a>

### TorchCompileVAE

Workflow ID `TorchCompileVAE` · Menu `KJNodes/torchcompile`

![TorchCompileVAE · wiring diagram](../docs-cn/art/node-226.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `VAE` | VAE |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `compile_encoder` | `BOOLEAN` | Boolean |
| Required | `compile_decoder` | `BOOLEAN` | Boolean |
| Output 1 | `VAE` | `VAE` | VAE |

<a name="node-227"></a>

### VAE Decode Loop KJ

Workflow ID `VAEDecodeLoopKJ` · Menu `KJNodes/vae`

![VAE Decode Loop KJ · wiring diagram](../docs-cn/art/node-227.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `vae` | `VAE` | VAE |
| Required | `overlap_latent_frames` | `INT` | 2 to 8 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-228"></a>

### VAELoader KJ

Workflow ID `VAELoaderKJ` · Menu `KJNodes/vae`

![VAELoader KJ · wiring diagram](../docs-cn/art/node-228.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | `main_device` / `cpu` |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Output 1 | `VAE` | `VAE` | VAE |

<a name="node-229"></a>

### VAEMergeKJ

Workflow ID `VAEMergeKJ` · Menu `KJNodes/vae`

![VAEMergeKJ · wiring diagram](../docs-cn/art/node-229.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae_1` | `VAE` | VAE |
| Required | `vae_2` | `VAE` | VAE |
| Required | `ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `vae` | `VAE` | VAE |

<a name="node-230"></a>

### Apply RifleXRoPE WanVideo

Workflow ID `ApplyRifleXRoPE_WanVideo` · Menu `KJNodes/wan`

![Apply RifleXRoPE WanVideo · wiring diagram](../docs-cn/art/node-230.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `k` | `INT` | 1 to 100 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)
