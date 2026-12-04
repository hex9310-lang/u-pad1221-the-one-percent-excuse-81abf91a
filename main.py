import os

TEXT = 'I held on at 1% for twenty minutes out of pure spite, and now I am taking your unsaved work with me.'

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
for name in ("output.txt", "entry.txt"):
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
print(TEXT)
