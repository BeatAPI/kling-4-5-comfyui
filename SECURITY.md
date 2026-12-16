# Security Policy

## Protecting Your BeatAPI API Key

- Never hardcode `BEATAPI_API_KEY` inside ComfyUI workflow JSON files before sharing them.
- Set `BEATAPI_API_KEY` as an environment variable where ComfyUI runs.
- Rotate compromised keys immediately at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys).

## Reporting a Vulnerability

If you discover a security vulnerability in **BeatAPI/kling-4-5-comfyui**, please email **security@beatapi.io** with reproduction steps rather than opening a public issue. We acknowledge reports within 48 hours.
