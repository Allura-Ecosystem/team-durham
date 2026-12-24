"""Offline editorial ranking. No network, learned probabilities or release authority."""
import argparse
import json
from pathlib import Path

WEIGHTS = {
    "hook": dict(audience=30, stakes=25, clarity=20, curiosity=15, payoff=10),
    "cta": dict(relevance=25, value=20, specificity=15, ease=15, urgency=10, commercial=15),
}
GATES = {"hook": ("truth", "privacy", "fit"),
         "cta": ("truth", "privacy", "fit", "resource", "delivery", "responder")}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def evaluate(brief):
    require(isinstance(brief, dict), "Expected one brief")
    for key in ("audience", "channel", "objective"):
        require(nonempty(brief.get(key)), f"Missing {key}")
    goal = brief.get("goal")
    require(goal in ("engagement", "inquiry"), "Specify engagement or inquiry goal")
    rows = brief.get("variants")
    require(isinstance(rows, list) and rows, "Supply variants")
    results = {"hook": [], "cta": []}
    seen = set()
    for row in rows:
        require(isinstance(row, dict), "Invalid variant")
        tag, kind = row.get("id"), row.get("stage")
        require(nonempty(tag) and tag not in seen, "Missing or duplicate variant ID")
        seen.add(tag)
        require(nonempty(kind) and kind in WEIGHTS, f"{tag} missing stage")
        for key in ("line", "notes"):
            require(nonempty(row.get(key)), f"{tag} missing {key}")
        ratings, checks = row.get("ratings"), row.get("checks")
        weights = WEIGHTS[kind]
        require(isinstance(ratings, dict) and set(ratings) == set(weights), f"{tag} rating keys")
        require(isinstance(checks, dict) and set(checks) == set(GATES[kind]), f"{tag} check keys")
        holds = []
        score = 0
        for key, weight in weights.items():
            value = ratings[key]
            if value is None:
                holds.append(f"{key} unrated")
                continue
            require(type(value) is int and 0 <= value <= 2, f"{tag} invalid {key}")
            score += weight * value / 2
        points = None if holds else score
        exempt = set()
        if kind == "cta":
            action = row.get("action")
            require(action in ("self_service", "request_resource", "contact", "download"),
                    f"{tag} missing or invalid action")
            if action in ("self_service", "download"):
                exempt.add("responder")
            if action in ("self_service", "contact"):
                exempt.add("resource")
            if goal == "inquiry" and (action in ("self_service", "download")
                                      or ratings["commercial"] == 0):
                holds.append("no inquiry path")
        for key, state in checks.items():
            if state == "na" and key in exempt:
                continue
            require(state in ("pass", "unknown", "fail"), f"{tag} invalid {key} check")
            if state != "pass":
                holds.append(f"{key} {state}")
        results[kind].append(dict(id=tag, points=points, holds=holds))
    output = {"basis": "Editorial judgments only. No audience data or approval."}
    for stage, items in results.items():
        require(items, f"Missing {stage} stage")
        eligible = [x["points"] for x in items if not x["holds"]]
        best = max(eligible, default=None)
        output[stage] = dict(variants=items, shortlist=[
            x["id"] for x in items if not x["holds"] and x["points"] == best])
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(json.loads(args.brief.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
