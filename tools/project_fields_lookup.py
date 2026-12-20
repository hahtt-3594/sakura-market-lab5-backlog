"""Read the LAB-5 project's fields and build name -> id / option-name -> option-id maps."""
import json
from pathlib import Path

from gh_client import graphql

HERE = Path(__file__).parent
PSTATE = json.loads((HERE / "project-state.json").read_text(encoding="utf-8"))
PROJECT_ID = PSTATE["project_id"]

_Q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
 ... on ProjectV2FieldCommon{id name dataType}
 ... on ProjectV2SingleSelectField{options{id name}}
 ... on ProjectV2IterationField{configuration{iterations{id title startDate duration}}}}}}}}"""


def load_fields():
    nodes = graphql(_Q, {"p": PROJECT_ID})["node"]["fields"]["nodes"]
    out = {}
    for n in nodes:
        if not n:
            continue
        entry = {"id": n["id"], "type": n["dataType"]}
        if "options" in n:
            entry["options"] = {o["name"]: o["id"] for o in n["options"]}
        if n.get("configuration"):
            entry["options"] = {i["title"]: i["id"] for i in n["configuration"]["iterations"]}
            entry["iterations"] = n["configuration"]["iterations"]
        out[n["name"]] = entry
    return out
