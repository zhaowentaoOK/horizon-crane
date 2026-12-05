#!/bin/sh
set -e
mkdir -p /app/data/summaries
exec /app/.venv/bin/python /app/serve.py
