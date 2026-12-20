import os

ENTRY = '⭐⭐⭐⭐⭐ Less an alarm clock, more a tiny drill sergeant — it screams until I confess to crimes I only committed in dreams.'

assert "\n" not in ENTRY and len(ENTRY) <= 280, "entry must be one line"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"entry ready: {len(ENTRY)} chars written to {path}")
