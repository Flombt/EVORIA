"""Configuration, local HTTP and atomic file writes."""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, ProxyHandler

ROOT = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT / "Config" / "factory.json"
STAGE = ROOT / "Cache" / "ComfyOutput"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def config():
    return read_json(CONFIG_FILE)


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def write_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f"{path.name}.{os.getpid()}.{__import__('threading').get_ident()}.part")
    try:
        with temp.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def write_json(path, data):
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


class LocalError(RuntimeError):
    def __init__(self, message, status=0):
        super().__init__(message)
        self.status = status


def http(port, route, data=None, timeout=5):
    request = Request(f"http://127.0.0.1:{int(port)}{route}")
    if data is not None:
        request.data = json.dumps(data, ensure_ascii=False).encode("utf-8")
        request.add_header("Content-Type", "application/json")
    try:
        with build_opener(ProxyHandler({})).open(request, timeout=timeout) as reply:
            payload = reply.read()
            return json.loads(payload) if payload else {}
    except HTTPError as exc:
        raise LocalError(f"HTTP {exc.code} {route}: {exc.read(6000).decode('utf-8', 'replace')}", exc.code) from exc
    except (URLError, OSError) as exc:
        raise LocalError(f"{route}: {exc}") from exc


def key(value):
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")
