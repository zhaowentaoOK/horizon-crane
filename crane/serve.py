"""Horizon CraneCloud runner: daily scheduler + summary HTTP server.

- Serves generated digests on $PORT (default 8080) so CraneCloud can route
  its public HTTPS domain to this container.
- Runs `horizon --hours 24` once at startup when today's Chinese digest is
  missing, then every day at $RUN_AT (Asia/Shanghai, default 07:30).
- Optionally syncs config + summaries to a GitHub data repository through
  the GitHub Contents API ($DATA_REPO as owner/repo or a github.com URL,
  authenticated with $GITHUB_TOKEN) so digests survive container restarts
  and platform termination. No git binary needed.
- GET /status returns run state as JSON. GET /run?token=$RUN_TOKEN triggers
  an immediate run (disabled when RUN_TOKEN is unset).
"""

from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse
from zoneinfo import ZoneInfo

APP_DIR = Path("/app")
DATA_DIR = Path(os.environ.get("DATA_DIR", "/app/data"))
SUMMARIES_DIR = DATA_DIR / "summaries"
PORT = int(os.environ.get("PORT", "8080"))
RUN_AT = os.environ.get("RUN_AT", "07:30")
TZ = ZoneInfo("Asia/Shanghai")

state = {
    "last_run_started": None,
    "last_run_finished": None,
    "last_exit_code": None,
    "running": False,
    "next_run": None,
}
state_lock = threading.Lock()


def log(msg: str) -> None:
    print(f"[horizon-crane {datetime.now(TZ).isoformat()}] {msg}", flush=True)


def _repo_slug() -> str | None:
    raw = os.environ.get("DATA_REPO", "").strip() or os.environ.get("DATA_REPO_URL", "").strip()
    if not raw:
        return None
    m = re.search(r"github\.com[/:]([^/]+/[^/.]+)", raw)
    if m:
        return m.group(1)
    if re.fullmatch(r"[^/\s]+/[^/\s]+", raw):
        return raw
    return None


def _gh(method: str, path: str, body: dict | None = None) -> tuple[int, object]:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "horizon-crane",
            **({"Authorization": f"Bearer {token}"} if token else {}),
            **({"Content-Type": "application/json"} if body is not None else {}),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, {}


def _gh_get_file(slug: str, path: str) -> tuple[bytes, str] | None:
    status, data = _gh("GET", f"/repos/{slug}/contents/{quote(path)}")
    if status != 200 or not isinstance(data, dict) or data.get("type") != "file":
        return None
    return base64.b64decode(data.get("content", "")), data.get("sha", "")


def _gh_put_file(slug: str, path: str, content: bytes) -> bool:
    existing = _gh_get_file(slug, path)
    if existing and existing[0] == content:
        return True
    body = {
        "message": f"Horizon sync {path} {datetime.now(TZ).date().isoformat()}",
        "content": base64.b64encode(content).decode(),
    }
    if existing:
        body["sha"] = existing[1]
    status, _ = _gh("PUT", f"/repos/{slug}/contents/{quote(path)}", body)
    return status in (200, 201)


def sync_in() -> None:
    slug = _repo_slug()
    if not slug:
        log("DATA_REPO not set; using baked-in config, summaries are ephemeral")
        return
    try:
        cfg = _gh_get_file(slug, "config.json")
        if cfg:
            (DATA_DIR / "config.json").write_bytes(cfg[0])
            log("config.json restored from data repo")
        status, listing = _gh("GET", f"/repos/{slug}/contents/summaries")
        if status == 200 and isinstance(listing, list):
            SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)
            count = 0
            for entry in listing:
                name = entry.get("name", "")
                if name.startswith("horizon-") and name.endswith(".md"):
                    got = _gh_get_file(slug, f"summaries/{name}")
                    if got:
                        (SUMMARIES_DIR / name).write_bytes(got[0])
                        count += 1
            log(f"summaries restored from data repo: {count}")
    except Exception as exc:  # keep serving even if sync fails
        log(f"sync_in failed: {exc}")


def sync_out() -> None:
    slug = _repo_slug()
    if not slug:
        return
    try:
        ok = True
        cfg = DATA_DIR / "config.json"
        if cfg.exists():
            ok = _gh_put_file(slug, "config.json", cfg.read_bytes()) and ok
        for f in sorted(SUMMARIES_DIR.glob("horizon-*.md")):
            ok = _gh_put_file(slug, f"summaries/{f.name}", f.read_bytes()) and ok
        log("sync_out: pushed to data repo" if ok else "sync_out: some files failed")
    except Exception as exc:
        log(f"sync_out failed: {exc}")


def run_horizon() -> None:
    with state_lock:
        if state["running"]:
            log("run already in progress; skipping")
            return
        state["running"] = True
        state["last_run_started"] = datetime.now(TZ).isoformat()
    try:
        log("running horizon --hours 24")
        proc = subprocess.run(
            ["/app/.venv/bin/horizon", "--hours", "24"],
            cwd=str(APP_DIR), timeout=3600,
        )
        with state_lock:
            state["last_exit_code"] = proc.returncode
        log(f"horizon finished with exit code {proc.returncode}")
        if proc.returncode == 0:
            sync_out()
    except Exception as exc:
        with state_lock:
            state["last_exit_code"] = -1
        log(f"horizon run failed: {exc}")
    finally:
        with state_lock:
            state["running"] = False
            state["last_run_finished"] = datetime.now(TZ).isoformat()


def today_zh_summary() -> Path:
    return SUMMARIES_DIR / f"horizon-{datetime.now(TZ).date().isoformat()}-zh.md"


def next_run_time() -> datetime:
    hh, mm = (int(x) for x in RUN_AT.split(":"))
    now = datetime.now(TZ)
    nxt = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
    if nxt <= now:
        nxt += timedelta(days=1)
    return nxt


def scheduler() -> None:
    sync_in()
    if not today_zh_summary().exists():
        log("today's zh digest missing; running now")
        run_horizon()
    while True:
        nxt = next_run_time()
        with state_lock:
            state["next_run"] = nxt.isoformat()
        wait = max(1, (nxt - datetime.now(TZ)).total_seconds())
        log(f"next scheduled run at {nxt.isoformat()}")
        time.sleep(wait)
        run_horizon()


def list_summaries() -> list[Path]:
    if not SUMMARIES_DIR.exists():
        return []
    return sorted(SUMMARIES_DIR.glob("horizon-*.md"), reverse=True)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # quieter logs
        log(fmt % args)

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        if path == "/health":
            self._send(200, b"ok", "text/plain; charset=utf-8")
            return
        if path == "/status":
            with state_lock:
                payload = dict(state)
            payload["summaries"] = [p.name for p in list_summaries()]
            self._send(200, json.dumps(payload, ensure_ascii=False).encode(),
                       "application/json; charset=utf-8")
            return
        if path == "/run":
            token = os.environ.get("RUN_TOKEN", "")
            given = parse_qs(parsed.query).get("token", [""])[0]
            if not token or given != token:
                self._send(403, b"forbidden", "text/plain; charset=utf-8")
                return
            threading.Thread(target=run_horizon, daemon=True).start()
            self._send(202, b"run started", "text/plain; charset=utf-8")
            return
        if path in ("/latest-zh", "/latest-en"):
            lang = "zh" if path.endswith("zh") else "en"
            files = [p for p in list_summaries() if p.name.endswith(f"-{lang}.md")]
            if not files:
                self._send(404, b"no digest yet", "text/plain; charset=utf-8")
                return
            self._send(200, files[0].read_bytes(), "text/plain; charset=utf-8")
            return
        if path.startswith("/summaries/"):
            name = Path(path).name
            target = SUMMARIES_DIR / name
            if target.exists() and target.suffix == ".md":
                self._send(200, target.read_bytes(), "text/plain; charset=utf-8")
                return
            self._send(404, b"not found", "text/plain; charset=utf-8")
            return
        # index
        items = "".join(
            f'<li><a href="/summaries/{p.name}">{p.name}</a></li>' for p in list_summaries()
        ) or "<li>暂无日报，首跑完成后刷新</li>"
        html = (
            "<!doctype html><html lang=\"zh\"><head><meta charset=\"utf-8\">"
            "<title>Horizon 日报</title></head><body>"
            "<h1>🌅 Horizon 日报</h1>"
            f"<p>最新中文版：<a href=\"/latest-zh\">/latest-zh</a> · "
            f"English: <a href=\"/latest-en\">/latest-en</a></p><ul>{items}</ul>"
            "</body></html>"
        )
        self._send(200, html.encode(), "text/html; charset=utf-8")


def main() -> None:
    SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)
    threading.Thread(target=scheduler, daemon=True).start()
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    log(f"serving on port {PORT}, daily run at {RUN_AT} Asia/Shanghai")
    server.serve_forever()


if __name__ == "__main__":
    main()
