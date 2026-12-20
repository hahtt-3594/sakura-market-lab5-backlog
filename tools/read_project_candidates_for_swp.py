"""Read-only adapter for estimate-swp: GitHub Project items + issue detail -> normalized candidates.

Every external call passes the skill's tool_policy.py preflight first (exit 0 required).
Output: candidates.json  ({"candidates": [...], "options": {...}}) ready for selection.py.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

GH = shutil.which("gh") or "gh"
SKILL = Path(os.environ.get("ESTIMATE_SWP_SCRIPTS", "estimate-swp/scripts"))
OWNER, REPO, PROJECT = "hahtt-3594", "sakura-market-lab5-backlog", "1"
HERE = Path(__file__).parent

ISSUES_Q = """query($o:String!,$r:String!,$c:String){repository(owner:$o,name:$r){issues(first:50,after:$c,
orderBy:{field:CREATED_AT,direction:ASC}){pageInfo{hasNextPage endCursor}
nodes{number title body url state labels(first:20){nodes{name}} parent{number}}}}}"""


def preflight(descriptor):
    p = subprocess.run([sys.executable, str(SKILL / "tool_policy.py"), "--stdin"],
                       input=json.dumps(descriptor).encode(), capture_output=True)
    if p.returncode != 0:
        sys.exit(f"preflight denied ({p.returncode}): {p.stdout.decode()} {p.stderr.decode()}")


def gh(args, payload=None):
    p = subprocess.run([GH] + args, input=json.dumps(payload).encode() if payload else None, capture_output=True)
    if p.returncode != 0:
        sys.exit("gh read failed: " + p.stderr.decode("utf-8", "replace")[:400])
    return json.loads(p.stdout.decode("utf-8"))


def read_project_items():
    argv = ["project", "item-list", PROJECT, "--owner", OWNER, "--format", "json", "--limit", "500"]
    preflight({"family": "github-cli", "argv": argv})
    return gh(argv)["items"]


def read_issues():
    preflight({"family": "github-graphql", "document": ISSUES_Q})
    out, cursor = [], None
    while True:
        body = {"query": ISSUES_Q, "variables": {"o": OWNER, "r": REPO, "c": cursor}}
        page = gh(["api", "graphql", "--input", "-"], body)["data"]["repository"]["issues"]
        out += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return out
        cursor = page["pageInfo"]["endCursor"]


def main():
    items = {i["content"]["number"]: i for i in read_project_items() if i.get("content", {}).get("number")}
    ref = lambda n: f"{OWNER}/{REPO}#{n}"
    candidates, notes = [], []
    for iss in read_issues():
        item = items.get(iss["number"])
        if item is None:
            notes.append(f"#{iss['number']} not on project board")
            continue
        sprint = item.get("sprint", {}).get("title") if isinstance(item.get("sprint"), dict) else None
        candidates.append({
            "sourceType": "github", "issueRef": ref(iss["number"]), "url": iss["url"],
            "title": iss["title"], "body": iss["body"],
            "labels": sorted({l["name"] for l in iss["labels"]["nodes"]}),
            "issueType": "epic" if item.get("loại") == "Epic" else "task",
            "state": iss["state"].lower(), "status": item.get("status"),
            "sprints": [sprint] if sprint else [], "milestones": [],
            "parentRef": ref(iss["parent"]["number"]) if iss.get("parent") else None,
            "project": f"{OWNER}/{REPO}", "period": None,
            "provenance": {"retrievedVia": "gh", "detailStatus": "full",
                           "fields": ["body", "labels", "title", "url"], "notes": []},
        })
    out = {"candidates": candidates,
           "options": {"existingEstimateCheck": "unavailable"}}
    (HERE / "candidates.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(len(candidates), "candidates;", notes[:5])


if __name__ == "__main__":
    main()
