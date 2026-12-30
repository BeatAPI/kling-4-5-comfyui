<p align="center">
  <a href="https://beatapi.io/kling-4.5-api">
    <img src="assets/banner.svg" alt="Kling 4.5 ComfyUI Custom Nodes" width="100%" />
  </a>
</p>

# Kling 4.5 ComfyUI Custom Nodes

[![CI](https://github.com/BeatAPI/kling-4-5-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/kling-4-5-comfyui/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

Kling 4.5 is Kuaishou's video generation model for 4–45 second clips with synchronized stereo audio and first- and last-frame control.

The ComfyUI nodes submit video jobs to the API. Connect a draft task ID to the final render step to keep the approved shot.

[Kling 4.5 API](https://beatapi.io/kling-4.5-api) · [Kling 4.5 video examples and prompts](https://beatapi.io/kling-4-5-prompts) · [API pricing](https://beatapi.io/pricing) · [Kling 4.5 API reference](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview)

[Create an API key](https://beatapi.io/dashboard/apikeys)

## Included Nodes (`BeatAPI/Kling 4.5`)

| Node Class | Display Name | Purpose |
| --- | --- | --- |
| `BeatAPIKling45VideoNode` | `BeatAPI Kling 4.5 Video` | Text-to-video, first/last frame image-to-video, 4–45s, 6 aspect ratios, synced stereo audio, 480p Draft Mode (`draft: true`) or 1080p Final. Also supports legacy `kling-v4` / `kling-v4-flash`. |
| `BeatAPIKling45FinalizeDraftNode` | `BeatAPI Kling 4.5 Promote Draft to 1080p` | Takes `draft_task_id` from a succeeded 480p draft (within 7 days) and renders its 1080p final video. |
| `BeatAPIKling45VideoSaver` | `BeatAPI Kling 4.5 Save Video (MP4)` | Downloads `video_url` directly to your local ComfyUI `output/` directory with zero extra packages. |

## Ready-to-Import ComfyUI Workflows

- [`workflows/text-to-video.json`](workflows/text-to-video.json) - 8-second 1080p text-to-video with synced stereo audio + local MP4 saver.
- [`workflows/image-to-video.json`](workflows/image-to-video.json) - `LoadImage` → automatic `POST /v1/files` upload → `BeatAPIKling45VideoNode` → `BeatAPIKling45VideoSaver`.
- [`workflows/draft-to-final.json`](workflows/draft-to-final.json) - Two-stage **480p Draft (`draft: true`) → `BeatAPIKling45FinalizeDraftNode` (1080p) → MP4 saver**.

## Kling 4.5 pricing

Billed per output second. Synced stereo audio (`generate_audio`), aspect ratio, and frame inputs add **$0**. Failed or moderated jobs are **100% automatically refunded**. See [API pricing](https://beatapi.io/pricing).

| Model / Spec | Resolution | Per Second | 8s Clip | Notes |
| --- | --- | ---: | ---: | --- |
| `kling-v4.5-preview` (`kling-v4.5-preview-480p`) | `480p` (`draft: true`) | **$0.049** / s | **$0.392** | Draft Mode; promote to 1080p within 7 days |
| `kling-v4.5-preview` (`kling-v4.5-preview-1080p`) | `1080p` | **$0.1576** / s | **$1.2608** | 4–45s final render with synced stereo audio |
| `kling-v4-flash` (legacy) | `720p` | **$0.0799** / s | **$0.6392** | Legacy fast v4 tier |
| `kling-v4` (legacy) | `720p` / `1080p` | **$0.15** / **$0.23** / s | **$1.20** / **$1.84** | Legacy v4 tier |

## Installation

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/kling-4-5-comfyui.git
pip install -r kling-4-5-comfyui/requirements.txt
export BEATAPI_API_KEY="sk-your-beatapi-key"
```

Restart ComfyUI, then right-click the canvas and select **Add Node → BeatAPI → Kling 4.5**. Get your API key at [API key dashboard](https://beatapi.io/dashboard/apikeys).

## Running Tests

```bash
python3 -m py_compile __init__.py beatapi_client.py nodes.py tests/test_nodes.py
python3 -m unittest discover -s tests -v
```

## License

MIT - see [LICENSE](LICENSE).

## Companion repositories

| Repository | Use case |
| --- | --- |
| [kling-4-5-api](https://github.com/BeatAPI/kling-4-5-api) | Python client and API examples |
| [kling-4-5-mcp](https://github.com/BeatAPI/kling-4-5-mcp) | MCP tools for AI assistants |
| [n8n-nodes-kling-4-5](https://github.com/BeatAPI/n8n-nodes-kling-4-5) | n8n workflow automation |
| [kling-4-5-comfyui](https://github.com/BeatAPI/kling-4-5-comfyui) | ComfyUI nodes and workflows |
| [awesome-kling-4-5-prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts) | Prompts and credited video examples |
