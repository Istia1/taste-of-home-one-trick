import os

LINE = "Mom's chicken soup tastes like home because she fries the onion skins in the chicken fat first, so the broth turns gold and the whole house smells like Sunday before anyone is awake."

# Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 200 characters,
# not only white space. Fail loudly here rather than hand in an invalid entry.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "line outside the 1-200 character gate"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
except OSError:
    out_dir = os.getcwd()
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
print(LINE)
