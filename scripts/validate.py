import json, pathlib, sys
bad = 0
for p in pathlib.Path(".").rglob("*.json"):
    try: json.loads(p.read_text(encoding="utf-8"))
    except Exception as e: print("INVALID", p, e); bad += 1
sys.exit(bad)
