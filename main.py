import os
from pathlib import Path

ENTRY = (
    "3 p.m. status: empty, holding only a brown ring and memories. "
    "Refill me before I tell the stapler what you muttered in that 2 p.m. meeting."
)

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 159, len(ENTRY)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(f"entry.txt written: {len(ENTRY)} characters (limit 159)")
