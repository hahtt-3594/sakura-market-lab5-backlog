"""Simulated Sprint 1 (2026-12-07..2026-12-18, 10 working days): outcome data, burndown SVG, Project update.

`python simulate_sprint1_progress.py`        -> writes sprint1-sim.json + repo/progress/burndown-sprint1.svg
`python simulate_sprint1_progress.py apply`  -> also sets Status / Sprint / Giờ thực tế and closes Done issues
All data here is SIMULATED for the training lab (fictional team, no real progress).
"""
import json
import sys
from pathlib import Path

from add_issues_to_project_and_set_fields import SPRINT1_OWNER

HERE = Path(__file__).parent
DAYS = ["12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17", "12/18"]
DONE_DAY = {  # key -> working day (1..10) the item reached Done
    "E01-T01": 2, "E13-T02": 4, "E01-T09": 4, "E01-T13": 7, "E01-T07": 8, "E01-T10": 10,
    "E13-T01": 3, "E01-T02": 3, "E01-T03": 5, "E01-T04": 6, "E01-T05": 8,
    "E02-T06": 2, "E02-T05-S1": 3, "E11-T04": 5, "E11-T11": 6, "E05-T04-S1": 9,
    "E13-T12": 3, "E13-T11": 9,
    "E13-T10": 1, "E10-T04": 4, "E05-T06": 6, "E13-T08": 9,
}
OTHER_STATUS = {
    "E01-T08": "In Review", "E09-T06": "In Review", "E01-T15": "In Review",
    "E01-T11": "In Progress", "E05-T04-S2": "In Progress",
    "E01-T06": "Blocked", "E11-T20": "Blocked", "E08-T16": "Blocked", "E12-T04": "Blocked",
    "E01-T14": "Todo", "E08-T13-S1": "Todo",
}
ACTUAL_OVERRIDE = {"E01-T13": 13, "E01-T08": 14, "E01-T06": 7, "E01-T10": 11, "E13-T11": 11,
                   "E01-T11": 5, "E05-T04-S2": 3, "E01-T15": 7, "E09-T06": 8, "E11-T20": 3,
                   "E08-T16": 2, "E12-T04": 2, "E13-T10": 7, "E05-T06": 7}
SPRINT2_PLANNED = ["E01-T12", "E03-T01", "E03-T02", "E03-T03", "E03-T04", "E03-T05", "E03-T06", "E03-T07",
                   "E04-T01", "E04-T02", "E04-T07", "E07-T01", "E07-T02", "E02-T01",
                   "E08-T01", "E08-T02", "E08-T03", "E08-T04", "E08-T05", "E08-T06"]


def build():
    sh = json.loads((HERE / "swp-hours.json").read_text(encoding="utf-8"))
    assert set(DONE_DAY) | set(OTHER_STATUS) == set(SPRINT1_OWNER)
    committed = sum(sh[k]["swp"] for k in SPRINT1_OWNER)
    remaining = [committed - sum(sh[k]["swp"] for k, d in DONE_DAY.items() if d <= day) for day in range(0, 11)]
    ideal = [round(committed - committed * day / 10, 1) for day in range(0, 11)]
    items = {}
    for k in SPRINT1_OWNER:
        status = "Done" if k in DONE_DAY else OTHER_STATUS[k]
        actual = ACTUAL_OVERRIDE.get(k, sh[k]["hours"] if status == "Done" else 0)
        items[k] = {"status": status, "doneDay": DONE_DAY.get(k), "owner": SPRINT1_OWNER[k],
                    "swp": sh[k]["swp"], "hours": sh[k]["hours"], "actualHours": actual}
    sim = {"committedSWP": committed, "days": ["start"] + DAYS, "ideal": ideal, "remaining": remaining,
           "items": items, "sprint2Planned": SPRINT2_PLANNED}
    (HERE / "sprint1-sim.json").write_text(json.dumps(sim, ensure_ascii=False, indent=1), encoding="utf-8")
    return sim


def svg(sim):
    w, h, l, r, t, b = 720, 360, 56, 24, 48, 56
    n, top = len(sim["remaining"]), sim["committedSWP"]
    x = lambda i: l + (w - l - r) * i / (n - 1)
    y = lambda v: t + (h - t - b) * (1 - v / top)
    grid = "".join(f'<line x1="{l}" x2="{w - r}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e5e5e5"/>'
                   f'<text x="{l - 8}" y="{y(v) + 4:.1f}" text-anchor="end" font-size="12" fill="#666666">{v}</text>'
                   for v in range(0, top + 1, 25))
    labels = "".join(f'<text x="{x(i):.1f}" y="{h - b + 20}" text-anchor="middle" font-size="11" fill="#666666">{d}</text>'
                     for i, d in enumerate(sim["days"]))
    pts = lambda vals: " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vals))
    dots = "".join(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="4" fill="#257de0" stroke="#ffffff" stroke-width="2"/>'
                   for i, v in enumerate(sim["remaining"]))
    last = sim["remaining"][-1]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif" role="img" aria-label="Burndown Sprint 1 (giả lập): còn {last} trên {top} SWP ở ngày cuối">
<rect width="{w}" height="{h}" fill="#ffffff"/>
<text x="{l}" y="24" font-size="15" font-weight="bold" fill="#191919">Burndown Sprint 1 — SWP còn lại (dữ liệu giả lập)</text>
{grid}{labels}
<polyline points="{pts(sim["ideal"])}" fill="none" stroke="#666666" stroke-width="2" stroke-dasharray="6 4"/>
<polyline points="{pts(sim["remaining"])}" fill="none" stroke="#257de0" stroke-width="2"/>{dots}
<text x="{x(n - 1) - 4:.1f}" y="{y(last) + 22:.1f}" text-anchor="end" font-size="12" fill="#191919">Thực tế: còn {last} SWP</text>
<text x="{x(6) - 12:.1f}" y="{y(sim["ideal"][6]) + 22:.1f}" text-anchor="end" font-size="12" fill="#666666">Lý tưởng</text>
<text x="{l}" y="{h - 12}" font-size="11" fill="#666666">Trục ngang: ngày làm việc 2026-12-07 → 12-18 · Trục dọc: SWP chưa Done (cam kết {top} SWP, 33 việc)</text>
</svg>'''


def apply(sim):
    from gh_client import OWNER, REPO, graphql, rest
    from project_fields_lookup import PROJECT_ID, load_fields
    f = load_fields()
    state = json.loads((HERE / "project-items.json").read_text(encoding="utf-8"))
    issues = json.loads((HERE / "github-state.json").read_text(encoding="utf-8"))["issues"]
    backlog = json.loads((HERE.parent / "backlog" / "backlog.json").read_text(encoding="utf-8"))
    status = {k: v["status"] for k, v in sim["items"].items()}
    children = {}
    for it in backlog:
        if it.get("parent"):
            children.setdefault(it["parent"], []).append(it["key"])

    def roll(k):
        if k in status:
            return status[k]
        if k not in children:
            return "Todo"
        kids = [roll(c) for c in children[k]]
        status[k] = "Done" if all(s == "Done" for s in kids) else (
            "In Progress" if any(s != "Todo" for s in kids) else "Todo")
        return status[k]

    for it in backlog:
        status[it["key"]] = roll(it["key"])
    sel = lambda fld, opt: f'{{singleSelectOptionId:"{f[fld]["options"][opt]}"}}'
    ops = [(state[k], f["Status"]["id"], sel("Status", s)) for k, s in status.items()]
    for k, v in sim["items"].items():
        if v["actualHours"]:
            ops.append((state[k], f["Giờ thực tế"]["id"], f'{{number:{v["actualHours"]}}}'))
        if v["status"] != "Done":
            ops.append((state[k], f["Sprint"]["id"], f'{{iterationId:"{f["Sprint"]["options"]["Sprint 2"]}"}}'))
    def leaves(k):  # Sprint goes on leaf items only; containers already sum their children
        return [x for c in children[k] for x in leaves(c)] if k in children else [k]

    for k in [x for p in sim["sprint2Planned"] for x in leaves(p)]:
        ops.append((state[k], f["Sprint"]["id"], f'{{iterationId:"{f["Sprint"]["options"]["Sprint 2"]}"}}'))
    for k in [p for p in sim["sprint2Planned"] if p in children]:
        graphql(f'mutation{{clearProjectV2ItemFieldValue(input:{{projectId:"{PROJECT_ID}",itemId:"{state[k]}",'
                f'fieldId:"{f["Sprint"]["id"]}"}}){{projectV2Item{{id}}}}}}')
    for s in range(0, len(ops), 20):
        graphql("mutation{" + " ".join(
            f'm{i}:updateProjectV2ItemFieldValue(input:{{projectId:"{PROJECT_ID}",itemId:"{it}",fieldId:"{fid}",'
            f'value:{val}}}){{projectV2Item{{id}}}}' for i, (it, fid, val) in enumerate(ops[s:s + 20])) + "}")
    for k, s in status.items():
        if s == "Done":
            rest("PATCH", f"/repos/{OWNER}/{REPO}/issues/{issues[k]['number']}",
                 {"state": "closed", "state_reason": "completed"})
    print("ops", len(ops), "closed", sum(s == "Done" for s in status.values()))


if __name__ == "__main__":
    sim = build()
    out = HERE.parent / "progress"
    out.mkdir(exist_ok=True)
    (out / "burndown-sprint1.svg").write_text(svg(sim), encoding="utf-8")
    print("committed", sim["committedSWP"], "remaining", sim["remaining"])
    if "apply" in sys.argv:
        apply(sim)
