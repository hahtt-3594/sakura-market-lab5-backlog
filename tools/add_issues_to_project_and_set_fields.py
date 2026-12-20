"""Add every created issue to the LAB-5 project and set its planning fields.

Fields set here: Loại, Epic, Ưu tiên, Người phụ trách (giả định), Giờ ước lượng, Sprint (Sprint 1 only;
later sprints are planned in the sprint-simulation step). SWP is written after the estimate-swp run.
Idempotent via project-items.json (key -> item id); values are re-applied safely.
"""
import json
import sys
from pathlib import Path

from gh_client import graphql
from project_fields_lookup import PROJECT_ID, load_fields

HERE = Path(__file__).parent
ITEMS = HERE / "project-items.json"
ISSUE_STATE = HERE / "github-state.json"
BACKLOG = HERE.parent / "backlog" / "backlog.json"

SPRINT1 = {  # sprint1-proposal.md
    "Chi (BE)": ["E01-T01", "E01-T09", "E01-T13", "E01-T07", "E01-T08", "E01-T10", "E13-T02"],
    "Bình (BE)": ["E13-T01", "E01-T02", "E01-T03", "E01-T04", "E01-T05", "E01-T06", "E01-T11", "E01-T14"],
    "Dũng (FE)": ["E02-T06", "E02-T05-S1", "E11-T04", "E11-T11", "E09-T06", "E05-T04-S1", "E05-T04-S2"],
    "Giang (QA)": ["E13-T12", "E01-T15", "E08-T13-S1", "E13-T11"],
    "Minh (PL)": ["E11-T20", "E08-T16", "E12-T04", "E05-T06", "E13-T10", "E10-T04", "E13-T08"],
}
SPRINT1_OWNER = {k: p for p, ks in SPRINT1.items() for k in ks}
BE_BINH = {"E01", "E02", "E03", "E07", "E08", "E09"}
ROLE_OWNER = {"PL": "Minh (PL)", "FE": "Dũng (FE)", "QA": "Giang (QA)", "DevOps": "Bình (BE)"}


def owner_of(it):
    if it["key"] in SPRINT1_OWNER:
        return SPRINT1_OWNER[it["key"]]
    if it["type"] == "epic":
        return "Minh (PL)"
    if it["role"] == "BE":
        return "Bình (BE)" if it["key"][:3] in BE_BINH else "Chi (BE)"
    return ROLE_OWNER[it["role"]]


def kind_of(it, parents):
    if it["type"] == "epic":
        return "Epic"
    if it["type"] == "sub-issue":
        return "Sub-issue"
    return "Issue cha" if it["key"] in parents else "Issue"


def ensure_kind_options(fields):
    want = [("Epic", "PURPLE"), ("Issue cha", "ORANGE"), ("Issue", "BLUE"), ("Sub-issue", "GRAY")]
    if set(fields["Loại"]["options"]) == {n for n, _ in want}:
        return fields
    graphql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:"
            "{fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}",
            {"f": fields["Loại"]["id"], "o": [{"name": n, "color": c, "description": ""} for n, c in want]})
    return load_fields()


def add_items(items, issues, state):
    for it in items:
        if it["key"] in state or it["key"] not in issues:
            continue
        r = graphql("mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}",
                    {"p": PROJECT_ID, "c": issues[it["key"]]["node_id"]})
        state[it["key"]] = r["addProjectV2ItemById"]["item"]["id"]
        ITEMS.write_text(json.dumps(state, indent=1), encoding="utf-8")
    print("items in project:", len(state), flush=True)


def value_ops(it, item_id, fields, parents, epic_names):
    def sel(field, option):
        return (fields[field]["id"], f'{{singleSelectOptionId:"{fields[field]["options"][option]}"}}')

    ops = [sel("Loại", kind_of(it, parents)), sel("Epic", epic_names[it["key"][:3]]),
           sel("Ưu tiên", it["priority"]), sel("Người phụ trách (giả định)", owner_of(it)),
           (fields["Giờ ước lượng"]["id"], f'{{number:{it["estimateHours"]}}}')]
    if it["key"] in SPRINT1_OWNER:
        ops.append((fields["Sprint"]["id"], f'{{iterationId:"{fields["Sprint"]["options"]["Sprint 1"]}"}}'))
    return [(item_id, f, v) for f, v in ops]


def set_values(items, state, fields):
    parents = {i["parent"] for i in items if i.get("parent") and i["type"] != "issue"}
    epic_names = {n[:3]: n for n in fields["Epic"]["options"]}
    ops = [op for it in items if it["key"] in state
           for op in value_ops(it, state[it["key"]], fields, parents, epic_names)]
    for start in range(0, len(ops), 50):
        chunk = ops[start:start + 50]
        body = " ".join(
            f'm{i}:updateProjectV2ItemFieldValue(input:{{projectId:"{PROJECT_ID}",itemId:"{item}",'
            f'fieldId:"{field}",value:{val}}}){{projectV2Item{{id}}}}' for i, (item, field, val) in enumerate(chunk))
        graphql("mutation{" + body + "}")
        print("values", start + len(chunk), "/", len(ops), flush=True)


if __name__ == "__main__":
    items = json.loads(BACKLOG.read_text(encoding="utf-8"))
    issues = json.loads(ISSUE_STATE.read_text(encoding="utf-8"))["issues"]
    state = json.loads(ITEMS.read_text(encoding="utf-8")) if ITEMS.exists() else {}
    add_items(items, issues, state)
    if "values" in sys.argv:
        set_values(items, state, ensure_kind_options(load_fields()))
