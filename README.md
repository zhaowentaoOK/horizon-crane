# horizon-crane

Deployment files for running [Horizon](https://github.com/Thysrael/Horizon) (AI news digest) on CraneCloud.

- `config.wentao.json` — Horizon config with all nine sources enabled (RSS, Hacker News, Reddit, Telegram, X via Apify, GitHub, OpenBB, GDELT, Google News). Contains no secrets; keys are referenced by environment variable name only.
- `crane/` — container entrypoint: a small scheduler + HTTP server (`serve.py`) that runs Horizon daily at 07:30 Asia/Shanghai and serves the generated digests on port 8080. Digests optionally sync to a private data repo through the GitHub Contents API.
- `.github/workflows/build-image.yml` — builds the image (Horizon upstream pinned at commit `1af79d96c2633b9d826789866474abc34b5448ac`) and pushes it to GHCR as `horizon-crane:latest`.

Runtime environment variables (set on CraneCloud, never committed): `GOOGLE_API_KEY`, `APIFY_TOKEN`, `GITHUB_TOKEN`, `DATA_REPO`, `RUN_TOKEN`.
