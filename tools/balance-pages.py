import re, sys
F = "lookbook.html"
t = open(F, encoding="utf-8").read(-1)
V = '<div class="valley"></div>'
size = lambda x: len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", x, flags=re.S))).strip(" "))
starts = [m.start(0) for m in re.finditer(r'<div[^>]*class="spread[^"]*"', t)]
bounds = starts + [len(t)]
chunks = [t[bounds[i]:bounds[i+1]] for i in range(len(starts))]
def lopsided(c): l, r = c.split(V, 1); a, b = size(l), size(r); return abs(a - b) > 150 and min(a, b) / max(a, b) < 0.8
def ok(c): return V in c and "mirror-page" not in c and 'class="spread toc' not in c and "short-page" not in c and lopsided(c)
def mark(c): l, r = c.split(V, 1); a, b = size(l), size(r); return (l.replace('<div class="page', '<div class="page short-page', 1) + V + r) if a < b else (l + V + r.replace('<div class="page', '<div class="page short-page', 1))
def show(i, c): l, r = c.split(V, 1); print("spread", i, size(l), "vs", size(r), "-> lighter side", "left" if size(l) < size(r) else "right")
[show(i, c) for i, c in enumerate(chunks) if ok(c)]
new = [mark(c) if ok(c) else c for c in chunks]
if "--apply" in sys.argv: open(F, "w", encoding="utf-8").write(t[:starts[0]] + "".join(new)); print("APPLIED")
else: print("DRY RUN - add --apply to write")
