import json
import os
import sys
from pathlib import Path
from urllib.parse import urlparse


def _app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[1]


def load_client_config() -> dict:
    cfg_path = _app_dir() / "client_config.json"
    if not cfg_path.exists():
        return {}
    try:
        return json.loads(cfg_path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def get_api_base_url() -> str:
    env_api = os.getenv("CHAT_API_BASE_URL", "").strip()
    if env_api:
        return env_api.rstrip("/")

    cfg = load_client_config()
    api_base = (cfg.get("api_base_url") or "").strip()
    if api_base:
        return api_base.rstrip("/")

    server_origin = (cfg.get("server_origin") or "").strip()
    if server_origin:
        return server_origin.rstrip("/") + "/api"

    return "http://127.0.0.1:8000/api"


def get_ws_origin() -> str:
    env_ws = os.getenv("CHAT_WS_ORIGIN", "").strip()
    if env_ws:
        return env_ws.rstrip("/")

    cfg = load_client_config()
    ws_origin = (cfg.get("ws_origin") or "").strip()
    if ws_origin:
        return ws_origin.rstrip("/")

    server_origin = (cfg.get("server_origin") or "").strip()
    if server_origin:
        p = urlparse(server_origin)
        scheme = "wss" if p.scheme == "https" else "ws"
        return f"{scheme}://{p.netloc}"

    return "ws://127.0.0.1:8000"

