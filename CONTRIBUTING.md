# Contributing to BeatAPI/kling-4-5-comfyui

Thank you for helping improve **BeatAPI/kling-4-5-comfyui**!

## Development Guidelines

1. **Follow the live BeatAPI OpenAPI contract:** all generation calls target `https://api.beatapi.io/v1/videos/tasks` with `Authorization: Bearer <BEATAPI_API_KEY>` and `Idempotency-Key`. See [Kling 4.5 Preview API Reference](https://docs.beatapi.io/api-reference/video-api/kling-v4-5-preview).
2. **Never commit secrets or real API keys:** pass `BEATAPI_API_KEY` via environment variable or leave the node `api_key` widget empty in workflow JSONs.
3. **Keep dependencies minimal:** only `Pillow` / stdlib `urllib.request` are required.
4. **Run `python3 -m unittest discover -s tests -v` before opening a PR.**

## Reporting Issues

Open an issue at [github.com/BeatAPI/kling-4-5-comfyui/issues](https://github.com/BeatAPI/kling-4-5-comfyui/issues) with your ComfyUI version, Python version, and redacted error message.
