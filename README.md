# Iterable Image Path Saver for ComfyUI

A small ComfyUI custom node for saving an image batch to matching local file paths.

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
git clone https://github.com/YOUR_USERNAME/comfyui-iterable-image-path-saver.git
```

Restart ComfyUI after installation.

## Publishing Notes

Before publishing to the Comfy Registry, update `pyproject.toml`:

- Replace `YOUR_USERNAME` in the repository URL.
- Replace `YOUR_PUBLISHER_ID` with your Comfy Registry publisher id.
- Choose a final package name. The `project.name` is permanent after publishing.

Then publish with:

```powershell
comfy node publish
```

Official docs: https://docs.comfy.org/registry/publishing
