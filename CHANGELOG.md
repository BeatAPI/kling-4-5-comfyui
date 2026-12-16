# Changelog

All notable changes to **BeatAPI/kling-4-5-comfyui** are documented in this file.

## [2.0.0] - 2026-12-16

### Changed
- Upgraded ComfyUI custom nodes to live **Kling 4.5 Preview** (`kling-v4.5-preview`) under category `BeatAPI/Kling 4.5`.
- Renamed nodes to `BeatAPIKling45VideoNode` and `BeatAPIKling45VideoSaver`, and added `BeatAPIKling45FinalizeDraftNode` for promoting 480p drafts (`draft_task_id`) to 1080p finals within 7 days.
- Added support for **4–45s duration**, **6 aspect ratios** (`16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`), **Draft Mode (`draft: true`)**, **synced stereo audio (`generate_audio`)**, and **first + last frame `IMAGE` tensor upload** via `POST /v1/files`.
- Updated starter workflows (`workflows/text-to-video.json`, `workflows/image-to-video.json`, `workflows/draft-to-final.json`).

## [1.0.0] - 2026-12-08

### Added
- Initial ComfyUI custom node pack with zero-dependency BeatAPI gateway client and CI verification.
