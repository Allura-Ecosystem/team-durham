"""Stress-test editorial choices without changing stored preflight evidence."""
import argparse
import json
from pathlib import Path
from preflight import WEIGHTS, evaluate, require

# Illustrative tradeoffs for private planning. These are not learned from outcomes.
PROFILES = {
    "hook": {
        "balanced": WEIGHTS["hook"],
        "buyer_recognition": dict(audience=45, stakes=20, clarity=15, curiosity=10, payoff=10),
        "immediate_consequence": dict(audience=15, stakes=40, clarity=20, curiosity=15, payoff=10),
    },
    "cta": {
        "balanced": WEIGHTS["cta"],
        "reader_utility": dict(relevance=25, value=30, specificity=15, ease=15, urgency=5, commercial=10),
        "qualified_inquiry": dict(relevance=20, value=10, specificity=15, ease=10, urgency=10, commercial=35),
    },
}


def decide(brief):
    base = evaluate(brief)
    variants = {row["id"]: row for row in brief["variants"]}
    result = {"basis": "Editorial sensitivity only. No outcome estimates or publication authority."}
    for stage, profiles in PROFILES.items():
        rows = base[stage]["variants"]
        eligible = [row["id"] for row in rows if not row["holds"]]
        holds = {row["id"]: row["holds"] for row in rows if row["holds"]}
        scores, first = {}, {}
        for name, weights in profiles.items():
            if name == "qualified_inquiry" and brief["goal"] != "inquiry":
                continue
            require(sum(weights.values()) == 100 and weights.keys() == WEIGHTS[stage].keys(),
                    "Invalid profile")
            points = {tag: sum(w * variants[tag]["ratings"][k] / 2 for k, w in weights.items())
                      for tag in eligible}
            scores[name] = points
            high = max(points.values(), default=None)
            first[name] = [tag for tag, value in points.items() if value == high]
        leaders = sorted({tag for tags in first.values() for tag in tags})
        if not eligible:
            status = "hold"
        elif len(eligible) == 1:
            status = "unopposed"
        elif len(leaders) == 1:
            status = "consistent across profiles"
        else:
            status = "test alternatives"
        result[stage] = dict(status=status, candidates=leaders, excluded=holds,
                             first=first, scores=scores)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        out = decide(json.loads(args.brief.read_text(encoding="utf-8")))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, allow_nan=False))
