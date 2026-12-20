"""Merge validated worker outputs with normalized evidence into the estimate-swp run payload.

Writes payload.json (calibrationStatus pending). Validation itself is done by
`estimate_swp.py validate`; this script only checks identity coverage per batch.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
EVIDENCE = ["sourceType", "issueRef", "url", "title", "body", "labels", "issueType", "state", "status",
            "sprints", "milestones", "functionRef", "activityType", "project", "period", "parentRef", "provenance"]
ASSESS = ["primaryDiscipline", "workType", "scopeSignature", "complexitySignature", "initialScope",
          "initialComplexity", "initialSWP", "confidence", "evidenceStatus", "rationale", "assumptions", "gaps",
          "supportingEvidence", "splitRecommended", "splitReason"]
PARENT = ["sourceType", "issueRef", "url", "title", "labels", "issueType", "state", "status", "sprints",
          "milestones", "project", "period", "parentRef", "provenance"]


def main():
    sel = json.loads((HERE / "selection.json").read_text(encoding="utf-8"))
    evidence = {x["issueRef"]: x for x in sel["selectedIssues"]}
    plan = json.loads((HERE / "plan.json").read_text(encoding="utf-8"))
    issues, problems = [], []
    for i, batch in enumerate(plan["batches"], 1):
        bid = f"batch-{i:03d}"
        out = json.loads((HERE / f"{bid}-output.json").read_text(encoding="utf-8"))
        got = {a["issueRef"]: a for a in out["assessments"]}
        want = {x["issueRef"] for x in batch}
        if set(got) != want or out.get("batchId") != bid:
            problems.append(f"{bid}: missing {sorted(want - set(got))} extra {sorted(set(got) - want)}")
            continue
        for ref in sorted(want):
            a = got[ref]
            row = {k: evidence[ref].get(k) for k in EVIDENCE}
            row.update({k: a[k] for k in ASSESS})
            row.update(finalScope=a["initialScope"], finalComplexity=a["initialComplexity"], finalSWP=a["initialSWP"],
                       calibration={"isRepresentative": False, "selectionReasons": [], "approvedScope": None,
                                    "approvedComplexity": None, "issueSpecific": False, "matchedRuleId": None,
                                    "scopeBandDelta": 0, "complexityBandDelta": 0, "saturated": False,
                                    "status": "unchanged"})
            issues.append(row)
    if problems:
        sys.exit("\n".join(problems))
    payload = {
        "schemaVersion": "2.0", "scoringModel": "standard-work-point", "scoringModelVersion": "swp-matrix-v2",
        "run": {"sourceFamily": "github", "sourceLabel": "hahtt-3594 project 1 — Sakura Market LAB-5",
                "sourceUrl": "https://github.com/users/hahtt-3594/projects/1", "project": "1", "period": None,
                "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "calibrationStatus": "pending", "processingLevel": "medium",
                "selection": sel["selection"],
                "assessors": {"primary": {"aiModel": "sonnet", "mode": "worker"}}},
        "issues": issues,
        "parents": [{k: p.get(k) for k in PARENT} for p in sel["selectedParents"]],
        "representatives": [], "corrections": [], "calibrationRules": [],
        "caveats": [
            "Takumi composition: confidence=composed; ask-expert=not-needed",
            "KPI Insight không áp dụng cho Project cá nhân này: kiểm tra estimate có sẵn = unavailable, chấm tất cả việc lá; không push KPI (--no-push-kpi).",
            "Worker chấm điểm chạy bằng agent model sonnet đọc gói dữ liệu từ file (agent worker chuyên dụng không có công cụ đọc file trong môi trường này).",
            "Trường 'Giờ ước lượng' trên Project là ước lượng trực tiếp trước khi chấm SWP; không dùng làm căn cứ chấm.",
        ],
    }
    (HERE / "payload.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    print(len(issues), "issues,", len(payload["parents"]), "parents")


if __name__ == "__main__":
    main()
