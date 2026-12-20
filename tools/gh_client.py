"""Thin wrapper around the gh CLI (REST + GraphQL) with retry on rate limits."""
import json
import shutil
import subprocess
import time

GH = shutil.which("gh") or "gh"
OWNER = "hahtt-3594"
REPO = "sakura-market-lab5-backlog"


def _run(args, payload=None, retries=6):
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    for attempt in range(retries):
        p = subprocess.run([GH] + args, input=data, capture_output=True)
        out = p.stdout.decode("utf-8", "replace")
        err = p.stderr.decode("utf-8", "replace")
        if p.returncode == 0:
            return json.loads(out) if out.strip() else {}
        low = (out + err).lower()
        if "rate limit" in low or "abuse" in low or "502" in low or "timeout" in low or "error connecting" in low or "eof" in low or "resource limits" in low:
            wait = 60 * (attempt + 1)
            print(f"  rate-limited/transient, sleeping {wait}s", flush=True)
            time.sleep(wait)
            continue
        raise RuntimeError(f"gh {' '.join(args[:3])} failed: {err.strip()} {out.strip()[:500]}")
    raise RuntimeError("gh retries exhausted")


def rest(method, path, payload=None):
    args = ["api", "-X", method, path, "-H", "Accept: application/vnd.github+json"]
    if payload is not None:
        args += ["--input", "-"]
    return _run(args, payload)


def graphql(query, variables=None):
    body = {"query": query, "variables": variables or {}}
    res = _run(["api", "graphql", "--input", "-"], body)
    if res.get("errors"):
        raise RuntimeError(json.dumps(res["errors"], ensure_ascii=False)[:800])
    return res["data"]
