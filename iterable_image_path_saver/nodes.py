from pathlib import Path
from typing import Iterable
import ast
import json

import numpy as np
from PIL import Image


def _is_non_string_iterable(value):
    return isinstance(value, Iterable) and not isinstance(value, (str, bytes, bytearray))


def _normalize_images(images):
    if hasattr(images, "detach"):
        images = images.detach().cpu().numpy()

    if isinstance(images, np.ndarray):
        if images.ndim == 3:
            return [images]
        if images.ndim == 4:
            return [image for image in images]

    if _is_non_string_iterable(images):
        normalized = []
        for image in images:
            normalized.extend(_normalize_images(image))
        return normalized

    return [images]


def _normalize_paths(save_paths):
    if isinstance(save_paths, str):
        stripped = save_paths.strip()

        if stripped.startswith("[") and stripped.endswith("]"):
            try:
                parsed = json.loads(stripped)
            except json.JSONDecodeError:
                parsed = ast.literal_eval(stripped)

            if _is_non_string_iterable(parsed):
                return [str(path) for path in parsed]

        paths = [line.strip() for line in save_paths.splitlines()]
        paths = [path for path in paths if path]
        return paths or [save_paths]

    if _is_non_string_iterable(save_paths):
        normalized = []
        for path in save_paths:
            normalized.extend(_normalize_paths(path))
        return normalized

    return [str(save_paths)]


def _to_pil_image(image):
    if hasattr(image, "detach"):
        image = image.detach().cpu().numpy()

    array = np.asarray(image)

    if array.ndim == 4 and array.shape[0] == 1:
        array = array[0]

    if array.ndim == 2:
        mode = "L"
    elif array.ndim == 3 and array.shape[-1] in (1, 3, 4):
        if array.shape[-1] == 1:
            array = array[..., 0]
            mode = "L"
        elif array.shape[-1] == 3:
            mode = "RGB"
        else:
            mode = "RGBA"
    else:
        raise ValueError(f"Unsupported image shape for saving: {array.shape}")

    if np.issubdtype(array.dtype, np.floating):
        array = np.clip(array, 0.0, 1.0)
        array = (array * 255.0).round().astype(np.uint8)
    elif array.dtype != np.uint8:
        array = np.clip(array, 0, 255).astype(np.uint8)

    pil_image = Image.fromarray(array, mode=mode)

    if pil_image.mode == "RGBA":
        background = Image.new("RGB", pil_image.size, (255, 255, 255))
        background.paste(pil_image, mask=pil_image.getchannel("A"))
        return background

    if pil_image.mode != "RGB":
        return pil_image.convert("RGB")

    return pil_image


def _format_path_preview(paths, max_items=20):
    shown_paths = [repr(path) for path in paths[:max_items]]
    if len(paths) > max_items:
        shown_paths.append(f"... {len(paths) - max_items} more")
    return "[" + ", ".join(shown_paths) + "]"


def _image_output_value(images):
    if _is_non_string_iterable(images):
        images = list(images)
        if len(images) == 1:
            return images[0]
    return images


class SaveIterableImagesToPaths:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "save_paths": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "C:/path/to/image_001.jpg",
                    },
                ),
            }
        }

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("images", "saved_paths")
    FUNCTION = "save_images"
    CATEGORY = "image/save"
    INPUT_IS_LIST = True
    OUTPUT_NODE = True

    def save_images(self, images, save_paths):
        image_items = _normalize_images(images)
        path_items = _normalize_paths(save_paths)

        if len(image_items) != len(path_items):
            raise ValueError(
                "images and save_paths must contain the same number of items. "
                f"Got {len(image_items)} image(s) and {len(path_items)} path(s). "
                "If you are typing paths into the node, put one path on each line. "
                f"Received paths: {_format_path_preview(path_items)}"
            )

        saved_paths = []
        for image, save_path in zip(image_items, path_items):
            path = Path(save_path).expanduser()
            path.parent.mkdir(parents=True, exist_ok=True)

            pil_image = _to_pil_image(image)
            pil_image.save(
                path,
                format="JPEG",
                quality=100,
                subsampling=0,
                optimize=False,
            )
            saved_paths.append(str(path))

        return (_image_output_value(images), "\n".join(saved_paths))


NODE_CLASS_MAPPINGS = {
    "SaveIterableImagesToPaths": SaveIterableImagesToPaths,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveIterableImagesToPaths": "Save Iterable Images To Paths",
}
