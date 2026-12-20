"""Create the public user-owned GitHub Project for LAB-5 and its custom fields.

Idempotent through project-state.json. Fields:
Status (Todo/In Progress/In Review/Blocked/Done), Sprint (iteration, 2 weeks),
Người phụ trách (giả định), Loại, Epic, Ưu tiên, SWP, Giờ ước lượng, Giờ thực tế.
"""
import json
from pathlib import Path

from gh_client import OWNER, REPO, graphql

HERE = Path(__file__).parent
PSTATE = HERE / "project-state.json"
TITLE = "Sakura Market LAB-5 — Backlog Product A"

PEOPLE = [("Minh (PL)", "PURPLE"), ("Bình (BE)", "BLUE"), ("Chi (BE)", "GREEN"),
          ("Dũng (FE)", "ORANGE"), ("Giang (QA)", "PINK")]
STATUS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"),
          ("Blocked", "RED"), ("Done", "GREEN")]
KINDS = [("Epic", "PURPLE"), ("Issue", "BLUE"), ("Sub-issue", "GRAY")]
PRIORITIES = [("P0", "RED"), ("P1", "ORANGE"), ("P2", "GRAY")]
SPRINTS = [("Sprint 1", "2026-12-07"), ("Sprint 2", "2026-12-21"), ("Sprint 3", "2027-01-04"),
           ("Sprint 4", "2027-01-18"), ("Sprint 5", "2027-02-01"), ("Sprint 6", "2027-02-15")]


def opts(pairs):
    return [{"name": n, "color": c, "description": ""} for n, c in pairs]


def main():
    st = json.loads(PSTATE.read_text(encoding="utf-8")) if PSTATE.exists() else {}
    if "project_id" not in st:
        ids = graphql("query($o:String!,$r:String!){user(login:$o){id} repository(owner:$o,name:$r){id}}",
                      {"o": OWNER, "r": REPO})
        p = graphql("mutation($o:ID!,$t:String!,$r:ID!){createProjectV2(input:{ownerId:$o,title:$t,repositoryId:$r})"
                    "{projectV2{id number url}}}",
                    {"o": ids["user"]["id"], "t": TITLE, "r": ids["repository"]["id"]})["createProjectV2"]["projectV2"]
        st.update(project_id=p["id"], number=p["number"], url=p["url"])
        PSTATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    pid = st["project_id"]
    graphql("mutation($p:ID!,$d:String!,$m:String!){updateProjectV2(input:{projectId:$p,public:true,"
            "shortDescription:$d,readme:$m}){projectV2{id}}}",
            {"p": pid, "d": "Backlog LAB-5 (bài tập AIDD for PL): epic → issue → sub-issue, SWP, giờ, sprint giả lập.",
             "m": f"Repo: https://github.com/{OWNER}/{REPO}\n\nTên thành viên là tên giả định. Không chứa dữ liệu thật."})

    fields = graphql("query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{"
                     "... on ProjectV2FieldCommon{id name}}}}}}", {"p": pid})["node"]["fields"]["nodes"]
    have = {f["name"]: f["id"] for f in fields if f}
    graphql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:"
            "{fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}",
            {"f": have["Status"], "o": opts(STATUS)})

    def create(name, dtype, extra=""):
        if name in have:
            return
        graphql(f"mutation($p:ID!,$n:String!){{createProjectV2Field(input:{{projectId:$p,dataType:{dtype},"
                f"name:$n{extra}}}){{projectV2Field{{... on ProjectV2FieldCommon{{id}}}}}}}}", {"p": pid, "n": name})
        print("field", name, flush=True)

    def sel(pairs):
        return ",singleSelectOptions:[" + ",".join(
            f'{{name:"{n}",color:{c},description:""}}' for n, c in pairs) + "]"

    epics = json.loads((HERE.parent / "backlog" / "backlog.json").read_text(encoding="utf-8"))
    epic_opts = [(e["key"] + " " + e["title"].split("] ", 1)[1][:40], "BLUE") for e in epics if e["type"] == "epic"]
    create("Người phụ trách (giả định)", "SINGLE_SELECT", sel(PEOPLE))
    create("Loại", "SINGLE_SELECT", sel(KINDS))
    create("Epic", "SINGLE_SELECT", sel(epic_opts))
    create("Ưu tiên", "SINGLE_SELECT", sel(PRIORITIES))
    create("SWP", "NUMBER")
    create("Giờ ước lượng", "NUMBER")
    create("Giờ thực tế", "NUMBER")
    iters = ",".join(f'{{title:"{t}",startDate:"{d}",duration:14}}' for t, d in SPRINTS)
    create("Sprint", "ITERATION",
           f',iterationConfiguration:{{startDate:"{SPRINTS[0][1]}",duration:14,iterations:[{iters}]}}')
    print(json.dumps(st, ensure_ascii=False))


if __name__ == "__main__":
    main()
