"""Validate paired A/B session records without running an agent."""
import argparse
import json
import math
from pathlib import Path

CASES = {c["id"] for c in json.loads(
    (Path(__file__).parent / "evals.json").read_text()
)["evals"]}


def validate(records):
    pairs = {}
    for record in records:
        for key in ("campaign", "skill_revision", "agent", "model", "environment"):
            if not isinstance(record.get(key), str) or not record[key].strip():
                raise ValueError(f"Invalid {key}")
        case, repetition = record["case"], record["repetition"]
        if type(case) is not int or case not in CASES or type(repetition) is not int or repetition < 1:
            raise ValueError("Invalid case or repetition")
        condition = record["condition"]
        if condition not in ("baseline", "treatment"):
            raise ValueError("Invalid condition")
        outcome = record["outcome"]
        result = record["result"]
        if outcome == "completed":
            if not isinstance(result, dict) or result.get("schema_version") != 1 or result.get("case") != case or type(result.get("functional_passed")) is not bool:
                raise ValueError("Invalid verifier result")
            if not isinstance(result.get("baseline"), str) or not result["baseline"]:
                raise ValueError("Missing baseline commit")
            for key in ("files", "added_lines", "removed_lines"):
                value = result["metrics"][key]
                if type(value) is not int or value < 0:
                    raise ValueError(f"Invalid metric {key}")
        elif outcome == "timeout":
            if result is not None:
                raise ValueError("Timeout must have null result")
        else:
            raise ValueError("Infrastructure errors must be archived separately")
        for key in ("elapsed_seconds", "tokens"):
            value = record[key]
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
                raise ValueError(f"Invalid {key}")
        if not isinstance(record["review"], str):
            raise ValueError("Invalid review")
        key = (record["campaign"], record["agent"], case, repetition)
        pair = pairs.setdefault(key, {})
        if condition in pair:
            raise ValueError(f"Duplicate condition: {key}")
        pair[condition] = record
    if not pairs:
        raise ValueError("No records")
    for key, pair in pairs.items():
        if set(pair) != {"baseline", "treatment"}:
            raise ValueError(f"Incomplete pair: {key}")
        for field in ("skill_revision", "model", "environment"):
            if pair["baseline"][field] != pair["treatment"][field]:
                raise ValueError(f"Mismatched {field}: {key}")
    return pairs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        pairs = validate([json.loads(path.read_text()) for path in args.files])
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))
    print(f"Valid pairs: {len(pairs)}")
