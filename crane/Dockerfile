# Horizon on CraneCloud: batch digest runner + summary server on port 8080.
# Based on the upstream Horizon Dockerfile (python slim + uv), with:
# - tzdata for the Asia/Shanghai schedule (data-repo sync uses the GitHub API)
# - the openbb extra installed by default (OpenBB financial news source)
# - crane/serve.py as entrypoint: daily scheduler + HTTP summary server
FROM python:3.12-slim

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends tzdata ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

COPY repo/pyproject.toml repo/uv.lock repo/README.md ./
COPY repo/src ./src
COPY repo/data ./data
COPY repo/profiles ./profiles

ARG EXTRAS="openbb"
RUN set -eu; \
    set --; \
    if [ -n "$EXTRAS" ]; then \
        old_ifs=$IFS; IFS=,; \
        for extra in $EXTRAS; do set -- "$@" --extra "$extra"; done; \
        IFS=$old_ifs; \
    fi; \
    uv sync --frozen --no-dev "$@"

# Zhao Wentao's all-sources config (validated against Horizon's models).
# Contains no secrets: keys are referenced by environment variable name only.
COPY config.wentao.json /app/data/config.json
COPY crane/serve.py /app/serve.py
COPY crane/entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

RUN useradd --create-home --uid 10001 horizon \
    && chown -R horizon:horizon /app

ENV PYTHONUNBUFFERED=1 \
    TZ=Asia/Shanghai \
    PORT=8080 \
    RUN_AT=07:30
USER horizon
EXPOSE 8080
ENTRYPOINT ["/app/entrypoint.sh"]
