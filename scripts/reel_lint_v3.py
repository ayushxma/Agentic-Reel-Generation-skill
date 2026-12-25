#!/usr/bin/env python3
"""Lint story-architecture fields in reel JSON; legacy plans receive warnings."""
import json, sys
def lint(path, strict=False):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    errors, warnings = [], []
    required = ("open_loop", "closing_beat", "rewatch_trigger")
    for key in required:
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            (errors if strict else warnings).append(f"missing {key}: add a clear, truthful story-design note")
    if data.get("open_loop") and data.get("closing_beat") and data["open_loop"] == data["closing_beat"]:
        warnings.append("open_loop and closing_beat are identical; check whether the payoff resolves the setup")
    return errors, warnings
if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    e, w = lint(args.spec, args.strict)
    for x in e: print("FAIL:", x)
    for x in w: print("WARN:", x)
    print("PASS" if not e else "FAIL")
    raise SystemExit(1 if e else 0)
