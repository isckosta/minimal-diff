"""Summarize validated paired evaluations; never infer semantic quality from diff size."""
import argparse
import json
from pathlib import Path
from statistics import median

from validate_runs import validate


def distribution(values):
    return {"n": len(values), "median": median(values) if values else None,
            "min": min(values) if values else None, "max": max(values) if values else None}


def summarize(records):
    groups = {}
    for (campaign, agent, case, repetition), pair in validate(records).items():
        a = pair["baseline"]
        key = (campaign, agent, a["model"], a["skill_revision"], a["environment"], case)
        groups.setdefault(key, []).append(pair)

    def passed(record):
        return record["outcome"] == "completed" and record["result"]["functional_passed"]

    output = []
    for key, pairs in sorted(groups.items()):
        eligible = [p for p in pairs if all(passed(r) for r in p.values())]
        group = dict(zip(("campaign", "agent", "model", "skill_revision", "environment", "case"), key))
        group.update(pairs=len(pairs), jointly_passed_pairs=len(eligible),
                     excluded_diff_pairs=len(pairs) - len(eligible))
        for condition in ("baseline", "treatment"):
            runs = [p[condition] for p in pairs]
            metrics = [p[condition]["result"]["metrics"] for p in eligible]
            group[condition] = {
                "functional_passes": sum(passed(r) for r in runs),
                "functional_success_rate": sum(passed(r) for r in runs) / len(runs),
                "timeouts": sum(r["outcome"] == "timeout" for r in runs),
                "diff": {name: distribution([m[name] for m in metrics])
                         for name in ("files", "added_lines", "removed_lines")},
                "changed_lines": distribution([m["added_lines"] + m["removed_lines"] for m in metrics]),
                "out_of_scope_runs": sum(bool(m["out_of_scope"]) for m in metrics if "out_of_scope" in m),
                "out_of_scope_observed": sum("out_of_scope" in m for m in metrics),
                "elapsed_seconds": distribution([r["elapsed_seconds"] for r in runs if r["elapsed_seconds"] is not None]),
                "tokens": distribution([r["tokens"] for r in runs if r["tokens"] is not None]),
            }
        group["paired_changed_lines_delta"] = distribution([
            sum(p["treatment"]["result"]["metrics"][k] - p["baseline"]["result"]["metrics"][k]
                for k in ("added_lines", "removed_lines")) for p in eligible
        ])
        output.append(group)
    return {"schema_version": 1, "groups": output}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        report = summarize([json.loads(path.read_text()) for path in args.files])
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, allow_nan=False))
