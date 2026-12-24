<p align="center">
  <a href="https://beatapi.io/kling-4.5-api">
    <img src="assets/banner.svg" alt="Kling 4.5 Preview ComfyUI Custom Nodes by BeatAPI" width="100%" />
  </a>
</p>

# Kling 4.5 Preview ComfyUI Custom Nodes (by BeatAPI)

[![CI](https://github.com/BeatAPI/kling-4-5-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/kling-4-5-comfyui/actions/workflows/ci.yml)
[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/kling-4.5-api)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

**[Kling 4.5 Preview API Page](https://beatapi.io/kling-4.5-api) ([中文](https://beatapi.io/zh/kling-4.5-api) · [日本語](https://beatapi.io/ja/kling-4.5-api)) · [Prompt Gallery](https://beatapi.io/kling-4-5-prompts) ([中文](https://beatapi.io/zh/kling-4-5-prompts)) · [Awesome Prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts) · [API Reference](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview) · [What Is Kling 4.5 Preview?](https://beatapi.io/blog/what-is-kling-4-5-preview) · [API Starter Kit](https://github.com/BeatAPI/kling-4-5-api) · [MCP Server](https://github.com/BeatAPI/kling-4-5-mcp) · [n8n Node](https://github.com/BeatAPI/n8n-nodes-kling-4-5)**

Cloud-hosted **ComfyUI custom nodes** for live **Kling 4.5 Preview** (`kling-v4.5-preview`) via BeatAPI (`POST https://api.beatapi.io/v1/videos/tasks`) — **zero local GPU VRAM required**. Generate 4–45s 1080p videos with synced stereo audio, animate first & last `IMAGE` tensors, iterate cheaply in **480p Draft Mode**, and promote winning takes to **1080p Finals** inside your ComfyUI graph.

## Included Nodes (`BeatAPI/Kling 4.5`)

| Node Class | Display Name | Purpose |
| --- | --- | --- |
| `BeatAPIKling45VideoNode` | `BeatAPI Kling 4.5 Preview Video` | Text-to-video, first/last frame image-to-video, 4–45s, 6 aspect ratios, synced stereo audio, 480p Draft Mode (`draft: true`) or 1080p Final. Also supports legacy `kling-v4` / `kling-v4-flash`. |
| `BeatAPIKling45FinalizeDraftNode` | `BeatAPI Kling 4.5 Promote Draft to 1080p` | Takes `draft_task_id` from a succeeded 480p draft (within 7 days) and renders its 1080p final video. |
| `BeatAPIKling45VideoSaver` | `BeatAPI Kling 4.5 Save Video (MP4)` | Downloads `video_url` directly to your local ComfyUI `output/` directory with zero extra packages. |

## Ready-to-Import ComfyUI Workflows

- [`workflows/text-to-video.json`](workflows/text-to-video.json) — 8-second 1080p text-to-video with synced stereo audio + local MP4 saver.
- [`workflows/image-to-video.json`](workflows/image-to-video.json) — `LoadImage` → automatic `POST /v1/files` upload → `BeatAPIKling45VideoNode` → `BeatAPIKling45VideoSaver`.
- [`workflows/draft-to-final.json`](workflows/draft-to-final.json) — Two-stage **480p Draft (`draft: true`) → `BeatAPIKling45FinalizeDraftNode` (1080p) → MP4 saver**.

## Verified Live BeatAPI Pricing

Billed per output second. Synced stereo audio (`generate_audio`), aspect ratio, and frame inputs add **$0**. Failed or moderated jobs are **100% automatically refunded**. See [beatapi.io/pricing](https://beatapi.io/pricing).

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

Restart ComfyUI, then right-click the canvas and select **Add Node → BeatAPI → Kling 4.5**. Get your API key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys).

## Running Tests

```bash
python3 -m py_compile __init__.py beatapi_client.py nodes.py tests/test_nodes.py
python3 -m unittest discover -s tests -v
```

## Related BeatAPI Projects & Resources

- **Kling 4.5 Preview Product Page & Playground:** [beatapi.io/kling-4.5-api](https://beatapi.io/kling-4.5-api) · [中文](https://beatapi.io/zh/kling-4.5-api) · [日本語](https://beatapi.io/ja/kling-4.5-api)
- **Kling 4.5 Prompt Gallery:** [beatapi.io/kling-4-5-prompts](https://beatapi.io/kling-4-5-prompts) · [中文画廊](https://beatapi.io/zh/kling-4-5-prompts)
- **Awesome Kling 4.5 Prompts (GitHub):** [BeatAPI/awesome-kling-4-5-prompts](https://github.com/BeatAPI/awesome-kling-4-5-prompts)
- **What Is Kling 4.5 Preview?:** [beatapi.io/blog/what-is-kling-4-5-preview](https://beatapi.io/blog/what-is-kling-4-5-preview)
- **API Documentation:** [beatapi.io/docs/api-reference/video-api/kling-v4-5-preview](https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview) · [beatapi.io/docs](https://beatapi.io/docs)
- **Python / Node.js / TypeScript / cURL Starter Kit:** [BeatAPI/kling-4-5-api](https://github.com/BeatAPI/kling-4-5-api)
- **MCP Server (Claude / Cursor / Glama):** [BeatAPI/kling-4-5-mcp](https://github.com/BeatAPI/kling-4-5-mcp)
- **n8n Community Node:** [BeatAPI/n8n-nodes-kling-4-5](https://github.com/BeatAPI/n8n-nodes-kling-4-5)

## License

MIT — see [LICENSE](LICENSE).
