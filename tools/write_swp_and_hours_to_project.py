"""Write reviewed SWP (from the validated estimate-swp payload) and converted hours to Project fields.

Rule: leaf hours = 3 + 1 x SWP (fixed 3h per leaf for PR/review/CI test + 1h per SWP).
Containers (Epic, Issue cha) = sum of their children for both SWP and hours.
Also writes swp-hours.json (key -> swp, hours, directHours) for the markdown deliverables.
"""
import json
from pathlib import Path

from gh_client import graphql
from project_fields_lookup import PROJECT_ID, load_fields

HERE = Path(__file__).parent
PAYLOAD = HERE / "final-payload.json"
BACKLOG = HERE.parent / "backlog" / "backlog.json"
ITEMS = HERE / "project-items.json"
FIXED_HOURS, HOURS_PER_SWP = 3, 1


def main():
    payload = json.loads(PAYLOAD.read_text(encoding="utf-8"))
    items = json.loads(BACKLOG.read_text(encoding="utf-8"))
    key_of = {i + 1: it["key"] for i, it in enumerate(items)}
    num = lambda ref: int(ref.split("#")[1])
    out = {}
    for row in payload["issues"]:
        k = key_of[num(row["issueRef"])]
        out[k] = {"swp": row["finalSWP"], "hours": FIXED_HOURS + HOURS_PER_SWP * row["finalSWP"]}
    children = {}
    for it in items:
        if it.get("parent"):
            children.setdefault(it["parent"], []).append(it["key"])

    def total(k):
        if k in out:
            return out[k]
        kids = [total(c) for c in children[k]]
        out[k] = {"swp": sum(x["swp"] for x in kids), "hours": sum(x["hours"] for x in kids)}
        return out[k]

    for it in items:
        total(it["key"])
        out[it["key"]]["directHours"] = it["estimateHours"]
    # container SWP must match the skill's derived rollup
    parents = {key_of[num(p["issueRef"])]: p["finalSWP"] for p in payload["parents"]}
    bad = {k: (v, out[k]["swp"]) for k, v in parents.items() if v != out[k]["swp"]}
    assert not bad, bad
    (HERE / "swp-hours.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    f = load_fields()
    state = json.loads(ITEMS.read_text(encoding="utf-8"))
    ops = []
    for k, v in out.items():
        ops.append((state[k], f["SWP"]["id"], v["swp"]))
        ops.append((state[k], f["Giờ ước lượng"]["id"], v["hours"]))
    for s in range(0, len(ops), 50):
        body = " ".join(f'm{i}:updateProjectV2ItemFieldValue(input:{{projectId:"{PROJECT_ID}",itemId:"{it}",'
                        f'fieldId:"{fid}",value:{{number:{val}}}}}){{projectV2Item{{id}}}}'
                        for i, (it, fid, val) in enumerate(ops[s:s + 50]))
        graphql("mutation{" + body + "}")
    leaves = [v for k, v in out.items() if k not in children]
    print("leaf SWP", sum(v["swp"] for v in leaves), "leaf hours", sum(v["hours"] for v in leaves), "ops", len(ops))


if __name__ == "__main__":
    main()
