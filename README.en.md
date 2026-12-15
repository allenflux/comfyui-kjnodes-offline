# KJNodes

[简体中文](README.md) · English

## About

Process image batches and video frames with masks, bounding boxes, and tracking data. Crop moving subjects and return each edit to its original position.

**Features**

- Scale per-frame crops with `crop_size_mult`
- Smooth bounding boxes across frames with `bbox_smooth_alpha`
- Rescale crops and control blending on each edge when restoring them

<a name="catalog"></a>

[Browse all 261 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Crop and restore a moving subject</summary>

1. Connect the original frames and masks to `Batch Crop From Mask`.
2. Keep the bounding boxes while editing each crop.
3. Pass the originals, edited crops and boxes to `Batch Uncrop`.
4. Adjust `border_blending` to soften the seams.

Nodes · [Batch Crop From Mask](docs-en/ports-15.md#node-141) · [Batch Uncrop](docs-en/ports-15.md#node-143)

![Crop and restore a moving subject (Chinese diagram)](docs-cn/art/workflow.svg)

![Batch Crop From Mask wiring diagram](docs-cn/art/node-141.svg)

</details>

<details>
<summary>Stretch to landscape</summary>

The CPU resize uses `bilinear` interpolation and `stretch` mode to turn a square image into a landscape frame.

Example node · [Resize Image v2](docs-en/ports-11.md#node-108)

![Stretch to landscape](docs-cn/art/node-108.svg)

</details>

## ComfyUI workflow

[Stretch to landscape · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/056-kj-resize.json)

The example stretches a `64 × 64` image to `96 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-kjnodes-offline@1.5.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Batch Crop From Mask`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
