"""ComfyUI custom nodes for Kling 4.5 Preview via BeatAPI."""
from __future__ import annotations

from typing import Any, Dict, List, Tuple

from .beatapi_client import (
    BeatAPIError,
    DEFAULT_MODEL,
    TASK_ID_RE,
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["kling-v4.5-preview", "kling-v4", "kling-v4-flash"]
RESOLUTIONS = ["1080p", "480p", "720p"]
ASPECT_RATIOS = ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]


def build_generation_payload(
    *,
    prompt: str,
    model: str,
    duration: int,
    resolution: str,
    aspect_ratio: str,
    draft: bool = False,
    generate_audio: bool = True,
    image_urls: List[str] | None = None,
) -> Dict[str, Any]:
    """Build a contract-compliant BeatAPI POST /v1/videos/tasks payload."""
    chosen_model = resolve_model(model)
    payload: Dict[str, Any] = {
        "model": chosen_model,
        "prompt": prompt,
        "duration": int(duration),
    }

    if chosen_model == DEFAULT_MODEL:
        if not (4 <= int(duration) <= 45):
            raise BeatAPIError("Kling 4.5 Preview duration must be between 4 and 45 seconds.")
        if draft:
            if resolution not in ("480p", "1080p"):
                raise BeatAPIError('Draft mode uses 480p only; choose "480p".')
            payload["draft"] = True
            payload["resolution"] = "480p"
        else:
            if resolution == "480p":
                raise BeatAPIError('480p is only for Draft Mode on Kling 4.5 Preview: enable draft=True.')
            if resolution != "1080p":
                raise BeatAPIError('Kling 4.5 Preview renders 1080p finals (or 480p with draft=True).')
            payload["resolution"] = "1080p"
        payload["aspect_ratio"] = aspect_ratio
        payload["generate_audio"] = bool(generate_audio)
        if image_urls:
            payload["images"] = image_urls[:2]
    else:
        payload["resolution"] = "720p" if resolution == "480p" else resolution
        if image_urls:
            payload["images"] = image_urls
        else:
            payload["aspect_ratio"] = aspect_ratio

    return payload


class BeatAPIKling45VideoNode:
    """Generate Kling 4.5 Preview videos on BeatAPI (4–45s, 1080p or 480p Draft Mode, first & last frames, stereo audio)."""

    CATEGORY = "BeatAPI/Kling 4.5"
    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("video_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "duration": ("INT", {"default": 5, "min": 4, "max": 45, "step": 1}),
                "resolution": (RESOLUTIONS, {"default": "1080p"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "16:9"}),
                "draft": ("BOOLEAN", {"default": False}),
                "generate_audio": ("BOOLEAN", {"default": True}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                "first_frame": ("IMAGE",),
                "last_frame": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 900, "min": 30, "max": 1800}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        duration: int,
        resolution: str,
        aspect_ratio: str,
        draft: bool = False,
        generate_audio: bool = True,
        api_key: str = "",
        custom_model_override: str = "",
        first_frame: Any = None,
        last_frame: Any = None,
        poll_timeout: int = 900,
    ) -> Tuple[str, str]:
        image_urls: List[str] = []
        if first_frame is not None:
            image_urls.append(upload_png_bytes(tensor_to_png_bytes(first_frame), api_key))
            if last_frame is not None:
                image_urls.append(upload_png_bytes(tensor_to_png_bytes(last_frame), api_key))

        payload = build_generation_payload(
            prompt=prompt,
            model=custom_model_override or model,
            duration=duration,
            resolution=resolution,
            aspect_ratio=aspect_ratio,
            draft=draft,
            generate_audio=generate_audio,
            image_urls=image_urls or None,
        )
        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        return (extract_media_url(task), str(task["id"]))


class BeatAPIKling45FinalizeDraftNode:
    """Promote a succeeded Kling 4.5 Preview 480p draft task (within 7 days) to a 1080p final video."""

    CATEGORY = "BeatAPI/Kling 4.5"
    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("video_url", "task_id")
    FUNCTION = "finalize"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "draft_task_id": ("STRING", {"forceInput": True}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "poll_timeout": ("INT", {"default": 900, "min": 30, "max": 1800}),
            },
        }

    def finalize(
        self,
        draft_task_id: str,
        api_key: str = "",
        poll_timeout: int = 900,
    ) -> Tuple[str, str]:
        clean_id = draft_task_id.strip()
        if not TASK_ID_RE.match(clean_id):
            raise BeatAPIError('draft_task_id must be "task_" followed by 32 letters or digits.')
        payload = {
            "model": DEFAULT_MODEL,
            "draft_task_id": clean_id,
            "resolution": "1080p",
        }
        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        return (extract_media_url(task), str(task["id"]))


class BeatAPIKling45VideoSaver:
    """Download a BeatAPI generated video_url to disk (zero extra dependencies)."""

    CATEGORY = "BeatAPI/Kling 4.5"
    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("file_path", "bytes_written")
    FUNCTION = "save_video"
    OUTPUT_NODE = True

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "video_url": ("STRING", {"forceInput": True}),
                "filename_prefix": ("STRING", {"default": "beatapi_kling_4_5"}),
                "output_dir": ("STRING", {"default": "output"}),
            },
            "optional": {
                "timeout_seconds": ("INT", {"default": 120, "min": 15, "max": 600}),
            },
        }

    def save_video(
        self,
        video_url: str,
        filename_prefix: str = "beatapi_kling_4_5",
        output_dir: str = "output",
        timeout_seconds: int = 120,
    ) -> Tuple[str, int]:
        import pathlib
        import time
        import urllib.request

        safe_prefix = (
            "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in filename_prefix).strip("_")
            or "beatapi_video"
        )
        dest_dir = pathlib.Path(output_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / f"{safe_prefix}_{int(time.time())}.mp4"
        req = urllib.request.Request(video_url, headers={"User-Agent": "beatapi-kling-4-5-comfyui/2.0.0"})
        with urllib.request.urlopen(req, timeout=int(timeout_seconds)) as resp:
            data = resp.read()
        dest.write_bytes(data)
        return (str(dest.resolve()), len(data))


NODE_CLASS_MAPPINGS = {
    "BeatAPIKling45VideoNode": BeatAPIKling45VideoNode,
    "BeatAPIKling45FinalizeDraftNode": BeatAPIKling45FinalizeDraftNode,
    "BeatAPIKling45VideoSaver": BeatAPIKling45VideoSaver,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPIKling45VideoNode": "BeatAPI Kling 4.5 Preview Video",
    "BeatAPIKling45FinalizeDraftNode": "BeatAPI Kling 4.5 Promote Draft to 1080p",
    "BeatAPIKling45VideoSaver": "BeatAPI Kling 4.5 Save Video (MP4)",
}
