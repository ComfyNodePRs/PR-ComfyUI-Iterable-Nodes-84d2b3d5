# Iterable Nodes for ComfyUI

Small ComfyUI custom nodes for iterable image and path workflows.

## Node

**Save Iterable Images To Paths**

Category: `image/save`

## Inputs

- `images`: A ComfyUI image or image batch.
- `save_paths`: One path per image. This can be a multiline string or a list-like string.

Supported path formats:

```text
C:/output/image_001.jpg
C:/output/image_002.jpg
C:/output/image_003.jpg
```

```text
["C:/output/image_001.jpg", "C:/output/image_002.jpg", "C:/output/image_003.jpg"]
```

The number of paths must match the number of images in the batch.

## Output

- `images`: Passes the original images through.
- `saved_paths`: Newline-separated paths that were written.

## JPEG Quality

The node saves JPEGs with Pillow using:

```python
quality=100
subsampling=0
```

JPEG is still a lossy format, even at quality 100. Use PNG or TIFF if you need mathematically lossless output.

## Installation

Clone this repository into your ComfyUI `custom_nodes` folder:

```powershell
cd C:/path/to/ComfyUI/custom_nodes
git clone https://github.com/mdl262/ComfyUI-Iterable-Nodes.git
```

Restart ComfyUI after installation.

## Install With ComfyUI-Manager

After this package is published to the Comfy Registry, it can be installed from ComfyUI-Manager by searching for:

```text
Iterable Nodes
```

## Publish To Comfy Registry

This repository includes the required Registry metadata in `pyproject.toml`.

The Registry package id is:

```text
iterable-nodes
```

That id is permanent after the first publish.

To publish manually:

```powershell
comfy node publish
```

To publish from GitHub Actions, add a repository secret named `REGISTRY_ACCESS_TOKEN` with your Comfy Registry API key, then run the `Publish to Comfy Registry` workflow.

Official docs: https://docs.comfy.org/registry/publishing
