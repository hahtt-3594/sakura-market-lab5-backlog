"""Create labels, issues (in backlog order) and sub-issue links in the LAB-5 repo.

Idempotent: progress is kept in github-state.json (key -> number/id/node_id).
Issue numbers are predicted as backlog index + 1 (fresh repo) so bodies can cite #N;
the script aborts if GitHub returns a different number.
"""
import json
import re
import sys
import time
from pathlib import Path

from gh_client import OWNER, REPO, rest
from pl_decision_notes import PL_NOTES

HERE = Path(__file__).parent
BACKLOG = HERE.parent / "backlog" / "backlog.json"
STATE = HERE / "github-state.json"

LABEL_COLORS = {"epic:": "5319e7", "area:": "0e8a16", "special:": "d93f0b"}
KEY_RE = re.compile(r"`?\b(E\d{2}(?:-T\d{2}(?:-S\d)?)?)\b`?")


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"issues": {}, "links": []}


def save_state(state):
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")


def render_body(item, numbers):
    def sub(m):
        key = m.group(1)
        return f"#{numbers[key]} `{key}`" if key in numbers else m.group(0)

    body = KEY_RE.sub(sub, item["body"])
    header = f"> Mã backlog: `{item['key']}` · Loại: {item['type']} · Vai trò: {item['role']} · Ưu tiên: {item['priority']}\n\n"
    note = PL_NOTES.get(item["key"])
    if note:
        body += "\n\n## Quyết định PL (LAB-5)\n" + "\n".join(f"- {n}" for n in note)
    return header + body


def ensure_labels(items):
    existing = {l["name"] for l in rest("GET", f"/repos/{OWNER}/{REPO}/labels?per_page=100")}
    for name in sorted({l for i in items for l in i["labels"]}):
        if name in existing:
            continue
        color = next(c for p, c in LABEL_COLORS.items() if name.startswith(p))
        rest("POST", f"/repos/{OWNER}/{REPO}/labels", {"name": name, "color": color})
        print("label", name, flush=True)


def create_issues(items, state):
    numbers = {it["key"]: i + 1 for i, it in enumerate(items)}
    for it in items:
        if it["key"] in state["issues"]:
            continue
        expected = numbers[it["key"]]
        res = rest("POST", f"/repos/{OWNER}/{REPO}/issues",
                   {"title": it["title"], "body": render_body(it, numbers), "labels": it["labels"]})
        if res["number"] != expected:
            save_state(state)
            sys.exit(f"number mismatch for {it['key']}: got {res['number']} expected {expected}")
        state["issues"][it["key"]] = {"number": res["number"], "id": res["id"], "node_id": res["node_id"]}
        save_state(state)
        print("issue", it["key"], "->", res["number"], flush=True)
        time.sleep(1.2)


def link_sub_issues(items, state):
    for it in items:
        parent = it.get("parent")
        if not parent or it["key"] in state["links"]:
            continue
        p = state["issues"][parent]["number"]
        rest("POST", f"/repos/{OWNER}/{REPO}/issues/{p}/sub_issues",
             {"sub_issue_id": state["issues"][it["key"]]["id"]})
        state["links"].append(it["key"])
        save_state(state)
        print("link", parent, "<-", it["key"], flush=True)
        time.sleep(0.8)


if __name__ == "__main__":
    items = json.loads(BACKLOG.read_text(encoding="utf-8"))
    state = load_state()
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step in ("labels", "all"):
        ensure_labels(items)
    if step in ("issues", "all"):
        create_issues(items, state)
    if step in ("links", "all"):
        link_sub_issues(items, state)
