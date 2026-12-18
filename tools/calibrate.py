#!/usr/bin/env python3
"""Fire one live request per target and report whether its success checks fit
the response that actually comes back.

    python tools/calibrate.py                # every target, ScrapingBee side
    python tools/calibrate.py --provider apify
    python tools/calibrate.py zillow bol

For each target it prints the status, size, page title, which `expect` markers
matched, and whether the response trips block detection — so the thresholds in
the target scripts can be set from real data instead of guesswork.

Costs a handful of credits per target. Run it after changing a target's
settings, not before every benchmark run.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
TARGETS = ROOT / "targets"
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")

from common import looks_blocked  # noqa: E402

TITLE = re.compile(r"(?is)<title[^>]*>(.*?)</title>")


def load_script(path: Path):
    spec = importlib.util.spec_from_file_location(f"t_{path.parent.name}_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_args(path: Path) -> dict:
    """Pull the keyword arguments out of the script's run(...) call."""
    src = path.read_text()
    out = {}
    for key in ("min_bytes", "expect", "blocked_if", "require_json", "urls_file"):
        m = re.search(rf"{key}=(\[[^\]]*\]|[^,\n]+)", src)
        if m:
            raw = m.group(1).strip().rstrip(",")
            try:
                out[key] = json.loads(raw.replace("_", "")) if key == "min_bytes" else json.loads(raw)
            except Exception:
                out[key] = raw.strip('"')
    return out


def first_input(target: str, urls_file) -> str | None:
    path = TARGETS / target / "urls.txt"
    if isinstance(urls_file, str):
        cand = (TARGETS / target / urls_file).resolve()
        if cand.exists():
            path = cand
    for name in ("urls.txt", "queries.txt", "prompts.txt"):
        if path.exists():
            break
        path = TARGETS / target / name
    if not path.exists():
        return None
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return None


def check(target: str, provider: str) -> str:
    script = TARGETS / target / f"{provider}.py"
    if not script.exists():
        return f"{target:<14} {provider:<11} -- no script"
    cfg = run_args(script)
    item = first_input(target, cfg.get("urls_file"))
    if not item:
        return f"{target:<14} {provider:<11} -- no input list"

    req = load_script(script).build_request(item)
    key = os.getenv("SCRAPINGBEE_API_KEY" if provider == "scrapingbee" else "APIFY_API_TOKEN", "")
    req.setdefault("headers", {})["Authorization"] = f"Bearer {key.strip()}"
    try:
        r = httpx.request(timeout=320, **req)
    except Exception as exc:
        return f"{target:<14} {provider:<11} ERR {type(exc).__name__}"

    body, status, cost = r.text, r.status_code, r.headers.get("Spb-Cost", "")
    note = ""
    if provider == "apify" and "api.apify.com" in str(r.request.url):
        # An Actor run answers with its dataset: an array of items. The field
        # names are the point of running this — they are what goes into
        # require_json once you know them.
        try:
            d = r.json()
            if isinstance(d, list) and d and isinstance(d[0], dict):
                note = f" items={len(d)} keys={sorted(d[0])}"
            elif isinstance(d, list):
                note = " EMPTY DATASET"
            elif isinstance(d, dict) and d.get("error"):
                body, note = "", f" error={str(d['error'])[:120]}"
        except Exception:
            pass

    expect = cfg.get("expect") or []
    hit = [m for m in expect if m.lower() in body.lower()]
    req_json = cfg.get("require_json") or []
    json_ok = ""
    if req_json:
        try:
            parsed = json.loads(body)
            if isinstance(parsed, list) and parsed:
                parsed = parsed[0]
            json_ok = " ".join(f"{k}={'ok' if parsed.get(k) else 'MISSING'}" for k in req_json)
        except Exception:
            json_ok = "not json"

    t = TITLE.search(body)
    title = re.sub(r"\s+", " ", t.group(1)).strip()[:48] if t else ""
    blocked = looks_blocked(body, tuple(cfg.get("blocked_if") or [])) if body else None
    min_bytes = cfg.get("min_bytes") or 0
    size_ok = "ok" if len(body) >= min_bytes else f"UNDER {min_bytes}"

    verdict = "PASS" if ((json_ok and "MISSING" not in json_ok and json_ok != "not json")
                         or (expect and hit and len(body) >= min_bytes)
                         or (not expect and not req_json and len(body) >= min_bytes)) else "FAIL"

    return (f"{target:<14} {provider:<11} [{status}] {len(body)//1024:>5}KB cost={cost:<3} {verdict}{note}\n"
            f"{'':<26} size={size_ok}  expect {len(hit)}/{len(expect)} {hit if hit else expect}\n"
            f"{'':<26} title={title!r}{'  BLOCKED:' + blocked if blocked else ''}"
            + (f"\n{'':<26} json: {json_ok}" if json_ok else ""))


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("targets", nargs="*")
    p.add_argument("--provider", choices=["scrapingbee", "apify"], default="scrapingbee")
    p.add_argument("--workers", type=int, default=5)
    a = p.parse_args()

    names = a.targets or sorted(d.name for d in TARGETS.iterdir() if d.is_dir())
    with ThreadPoolExecutor(a.workers) as ex:
        for line in ex.map(lambda n: check(n, a.provider), names):
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
