"""Record a proposed style change for later approval."""
import argparse
import datetime
import json
from pathlib import Path
from cfg import load_config

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", help="Project style change JSONL file")
    ap.add_argument("--field", required=True, choices=load_config("style_lock")["locked_fields"])
    ap.add_argument("--old", required=True, help="Old value as JSON")
    ap.add_argument("--new", required=True, help="New value as JSON")
    ap.add_argument("--reason", required=True)
    ap.add_argument("--requested-by", required=True)
    args = ap.parse_args()
    entry = {"timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
             "field": args.field, "old_value": json.loads(args.old),
             "new_value": json.loads(args.new), "reason": args.reason,
             "requested_by": args.requested_by, "status": "pending"}
    path = Path(args.file)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("Change request recorded as pending.")

if __name__ == "__main__":
    main()
