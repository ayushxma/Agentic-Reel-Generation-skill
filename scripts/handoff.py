#!/usr/bin/env python3
"""Create/verify SHA-256 handoff manifests for Reel pipeline artifacts."""
import argparse, hashlib, json
from pathlib import Path

def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("create")
    c.add_argument("manifest")
    c.add_argument("files", nargs="+")
    v = sub.add_parser("verify")
    v.add_argument("manifest")
    args = ap.parse_args()
    manifest = Path(args.manifest)
    if args.cmd == "create":
        records = []
        for item in args.files:
            p = Path(item)
            if not p.is_file():
                ap.error(f"missing artifact: {p}")
            records.append({"path": str(p), "sha256": digest(p), "bytes": p.stat().st_size})
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_text(json.dumps({"version": 1, "algorithm": "sha256", "artifacts": records}, indent=2) + "\n", encoding="utf-8")
        print(f"manifest created: {manifest} ({len(records)} artifacts)")
        return 0
    data = json.loads(manifest.read_text(encoding="utf-8"))
    errors = []
    for record in data.get("artifacts", []):
        p = Path(record["path"])
        if not p.is_file():
            errors.append(f"missing: {p}")
        elif digest(p) != record["sha256"]:
            errors.append(f"stale hash: {p}")
    if errors:
        print("FAIL\n" + "\n".join(errors))
        return 1
    print(f"PASS: {len(data.get('artifacts', []))} artifact hashes verified")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
