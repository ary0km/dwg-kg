#!/usr/bin/env python3
# Re-run offline validation against generated package.
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "work"))
from generate_d05_package import validate
r = validate()
print(json.dumps(r, ensure_ascii=False, indent=2))
raise SystemExit(0 if r["passed"] else 1)
