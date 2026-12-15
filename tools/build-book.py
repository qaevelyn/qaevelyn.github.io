#!/usr/bin/env python3
"""
build-book.py - Book 2 pagination engine (no dependencies, python3 stdlib only).

Reads:   books/consultancy/pages/NN-slug.md   (markdown + optional front matter)
Writes:  books/consultancy/NN-slug.html       (one shareable page per chapter)
         books/consultancy/index.html         (cover + table of contents, computed)
         books/index.html                     (shelf page, from books/books.json)

Page numbers are COMPUTED from the NN- prefix sort order - never hand-typed,
so they always reconcile. Each page gets "Page N of M" and prev/next nav.

Storefront fields (front matter, all optional - empty renders nothing):
  title, status, for, you_hand_over, you_receive, scope, price,
  receipts (comma-separated ids from receipts.json), sample (path or URL)

Shared config: books/consultancy/site.json (CTA, tagline, palette)
Receipt registry: books/consultancy/receipts.json ({id: {label, url}})
Chapter headers:  assets/books/consultancy/<slug>.svg (picked up if present)
Run from the repo root:  python3 tools/build-book.py books/consultancy
"""
import os, re, sys, glob, json, html, datetime

def load_json(path, default):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return default

def parse_md(path, receipts, base_url):
    """Return (title, fields, body_html) from a markdown file with optional front matter."""
    raw = open(path, encoding="utf-8").read()
    fields = {}
    if raw.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, re.S)
        if m:
            for line in m.group(1).split("\n"):
                kv = re.match(r"^([A-Za-z_]+):\s*[\"']?(.*?)[\"']?\s*$", line)
                if kv:
                    fields[kv.group(1)] = kv.group(2)
            raw = raw[m.end():]
    title = fields.get("title")
    return title, fields, md_to_html(raw.strip())

def md_to_html(md):
    """Minimal markdown -> HTML: headings, lists, blockquotes, bold, italics, links, code."""
    out, in_list = [], None
    def close_list():
        if in_list:
            out.append("</%s>" % in_list)
    for line in md.split("\n"):
        stripped = line.strip()
        if not stripped:
            close_list(); in_list = None
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            close_list(); in_list = None
            out.append("<h%d>%s</h%d>" % (len(m.group(1)), inline(m.group(2)), len(m.group(1))))
            continue
        m = re.match(r"^[-*]\s+(.*)$", stripped)
        if m:
            if in_list != "ul":
                close_list(); out.append("<ul>"); in_list = "ul"
            out.append("<li>%s</li>" % inline(m.group(1)))
            continue
        m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m:
            if in_list != "ol":
                close_list(); out.append("<ol>"); in_list = "ol"
            out.append("<li>%s</li>" % inline(m.group(1)))
            continue
        if stripped.startswith(">"):
            close_list(); in_list = None
            out.append("<blockquote>%s</blockquote>" % inline(stripped.lstrip("> ")))
            continue
        close_list(); in_list = None
        out.append("<p>%s</p>" % inline(stripped))
    close_list()
    return "\n".join(out)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s

def esc(s):
    return html.escape(s, quote=True)

OFFER_ROWS = [("for", "Who it is for"), ("you_hand_over", "You hand over"),
              ("you_receive", "You receive"), ("scope", "Fixed scope"),
              ("price", "Fixed price")]

def buy_block(fields, receipts):
    """The buy block: status label, offer rows, receipts, sample. Nothing renders if unset."""
    parts = []
    status = fields.get("status", "").strip()
    if status:
        parts.append('<p class="status">%s</p>' % esc(status))
    rows = []
    for key, label in OFFER_ROWS:
        v = fields.get(key, "").strip()
        if v:
            rows.append("<tr><th>%s</th><td>%s</td></tr>" % (esc(label), inline(v)))
    if rows:
        parts.append('<table class="offer">%s</table>' % "\n".join(rows))
    ids = [r.strip() for r in fields.get("receipts", "").split(",") if r.strip()]
    if ids:
        items = []
        for rid in ids:
            r = receipts.get(rid)
            url = (r or {}).get("url", "").strip()
            if url and not url.startswith("["):
                items.append('<li><a href="%s">%s</a></li>' % (esc(url), esc((r or {}).get("label", rid))))
            else:
                items.append("<li>%s [receipt pending]</li>" % esc((r or {}).get("label", rid)))
        parts.append('<ul class="receipts">%s</ul>' % "\n".join(items))
    sample = fields.get("sample", "").strip()
    if sample:
        parts.append('<p class="sample">Sample deliverable: <a href="%s">%s</a></p>' % (esc(sample), esc(sample)))
    if parts:
        return '<section class="buy">\n%s\n</section>' % "\n".join(parts)
    return ""

def page_css(pal):
    return """
:root { --ink: %(ink)s; --accent: %(accent)s; --accent2: %(accent2)s; --bg: %(bg)s; --rule: %(rule)s; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink);
  font: 18px/1.65 Georgia, 'Times New Roman', serif; }
main { max-width: 44rem; margin: 0 auto; padding: clamp(1.5rem, 5vw, 4rem) clamp(1rem, 4vw, 2rem) 3rem; }
h1 { font-size: clamp(1.8rem, 6vw, 2.6rem); line-height: 1.2; color: var(--accent); }
h2 { font-size: clamp(1.4rem, 4.5vw, 1.9rem); margin-top: 2.2em; }
h3 { font-size: 1.15rem; }
a { color: var(--accent); }
blockquote { border-left: 3px solid var(--accent); margin: 1.5em 0; padding: 0.2em 1.2em; color: #57534e; }
code { background: #f5f5f4; padding: 0.15em 0.4em; border-radius: 4px; font-size: 0.9em; }
header.chapter img { width: 100%%; height: auto; border: 1px solid var(--rule); border-radius: 10px;
  margin: 0 0 1.2rem; display: block; }
.buy { border: 1px solid var(--accent2); border-radius: 10px; background: #fffdf8;
  padding: 1.1rem 1.3rem; margin: 1.5rem 0 2rem; }
.status { display: inline-block; font: 0.8rem/1 system-ui, sans-serif; letter-spacing: 0.06em;
  text-transform: uppercase; color: #fff; background: var(--accent2); border-radius: 999px;
  padding: 0.35rem 0.8rem; margin: 0 0 0.8rem; }
table.offer { width: 100%%; border-collapse: collapse; }
table.offer th { text-align: left; width: 9.5rem; vertical-align: top; padding: 0.45rem 0.6rem 0.45rem 0;
  font-weight: normal; color: var(--accent2); white-space: nowrap; }
table.offer td { padding: 0.45rem 0; vertical-align: top; border-top: 1px solid var(--rule); }
table.offer tr:first-child th, table.offer tr:first-child td { border-top: 0; }
ul.receipts { list-style: none; margin: 0.9rem 0 0; padding: 0; font-size: 0.95rem; }
ul.receipts li { padding: 0.2rem 0; }
ul.receipts li::before { content: "\\2713  "; color: var(--accent2); }
p.sample { margin: 0.9rem 0 0; font-size: 0.95rem; }
p.cta { margin-top: 2.5rem; border-top: 1px solid var(--rule); padding-top: 1rem;
  font-family: system-ui, sans-serif; font-size: 0.95rem; color: #57534e; }
nav.pager { display: flex; justify-content: space-between; gap: 1rem; margin-top: 1.4rem;
  border-top: 1px solid var(--rule); padding-top: 1.2rem; }
.pageno { text-align: center; color: #78716c; font-size: 0.85rem;
  font-family: system-ui, sans-serif; margin-top: 1.5rem; }
.bookmark { font-family: system-ui, sans-serif; font-size: 0.85rem; color: #57534e;
  border: 1px solid var(--rule); border-radius: 8px; padding: 0.4rem 0.8rem;
  display: inline-block; margin-bottom: 2rem; }
@media print { nav.pager, .bookmark { display: none; } }
""" % pal

PAGE_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Book 2 — The Consultancy</title>
<style>{css}</style>
</head>
<body>
<main>
<p class="bookmark"><a href="./">Book 2 — The Consultancy</a> · <em>{tagline}</em></p>
<header class="chapter">{svg}</header>
<h1>{title}</h1>
{buy}
{body}
<p class="cta">{cta}</p>
<nav class="pager"><span>{prev}</span><span style="margin-left:auto">{next}</span></nav>
<p class="pageno">Page {n} of {m} · built {stamp}</p>
</main>
</body>
</html>
"""

COVER_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Book 2 — The Consultancy</title>
<style>{css}
main {{ max-width: 48rem; }}
h1 {{ font-size: clamp(2.2rem, 8vw, 3.4rem); }}
.intro {{ font-size: 1.1rem; color: #57534e; }}
table {{ width: 100%; border-collapse: collapse; }}
td {{ border-top: 1px solid var(--rule); padding: 0.9rem 0.2rem; vertical-align: top; }}
td.pg {{ white-space: nowrap; color: #78716c; font-family: system-ui, sans-serif;
  font-size: 0.85rem; padding-right: 1rem; }}
td a {{ text-decoration: none; }}
td a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<main>
<header class="chapter">{svg}</header>
<h1>Book 2 — The Consultancy</h1>
<p class="intro">{tagline}</p>
<table>
{rows}
</table>
<p class="pageno">{m} pages · page numbers computed from the source files · built {stamp}</p>
</main>
</body>
</html>
"""

SHELF_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Books — Evelyn Caro</title>
<style>
:root { --ink: %(ink)s; --accent: %(accent)s; --accent2: %(accent2)s; --bg: %(bg)s; --rule: %(rule)s; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink);
  font: 18px/1.65 Georgia, 'Times New Roman', serif; }
main { max-width: 64rem; margin: 0 auto; padding: clamp(2rem, 6vw, 4rem) clamp(1rem, 4vw, 2rem) 3rem; }
h1 { font-size: clamp(2rem, 7vw, 3rem); color: var(--accent); }
.tagline { font-size: 1.15rem; color: var(--accent2); font-style: italic; }
.shelf { display: flex; flex-wrap: wrap; gap: 2rem; margin-top: 2.5rem; }
.book { flex: 1 1 20rem; border: 1px solid var(--rule); border-radius: 12px;
  background: #fffdf8; padding: 1.4rem; max-width: 30rem; }
.book img { width: 100%%; height: auto; border-radius: 8px; border: 1px solid var(--rule); }
.book h2 { margin: 1rem 0 0.3rem; font-size: 1.35rem; }
.book h2 a { text-decoration: none; }
.book p { margin: 0.3rem 0 0; font-size: 0.98rem; color: #57534e; }
@media (max-width: 640px) { .shelf { flex-direction: column; } .book { max-width: none; } }
</style>
</head>
<body>
<main>
<h1>The Books</h1>
<p class="tagline">%(tagline)s</p>
<div class="shelf">
%(cards)s
</div>
</main>
</body>
</html>
"""

def build_shelf(book_dir, pal, tagline, stamp):
    """Shelf page at /books/index.html from books/books.json - a Book 3 is one new entry."""
    root = os.path.dirname(os.path.abspath(book_dir))
    entries = load_json(os.path.join(root, "books.json"), None)
    if not entries:
        return
    cards = []
    for e in entries:
        img = '<img src="%s" alt="%s">' % (esc(e["cover"]), esc(e.get("title", ""))) if e.get("cover") else ""
        cards.append('<div class="book">%s<h2><a href="%s">%s</a></h2><p>%s</p></div>'
                     % (img, esc(e["url"]), esc(e["title"]), esc(e.get("subtitle", ""))))
    out = SHELF_TMPL % dict(pal, tagline=esc(tagline), cards="\n".join(cards))
    open(os.path.join(root, "index.html"), "w", encoding="utf-8").write(out)
    print("OK  %s/index.html  (shelf: %d books)" % (root, len(entries)))

def main():
    book_dir = sys.argv[1] if len(sys.argv) > 1 else "books/consultancy"
    pages_src = sorted(glob.glob(os.path.join(book_dir, "pages", "*.md")))
    if not pages_src:
        sys.exit("NO PAGES: %s/pages/ has no .md files (TEMPLATE-page.md shows the format)" % book_dir)
    site = load_json(os.path.join(book_dir, "site.json"), {})
    receipts = load_json(os.path.join(book_dir, "receipts.json"), {})
    pal = {"ink": site.get("ink", "#1a1a2e"), "accent": site.get("accent", "#7c2d12"),
           "accent2": site.get("accent2", "#8b6f3d"), "bg": site.get("bg", "#faf9f7"),
           "rule": site.get("rule", "#d6d3d1")}
    tagline = site.get("shelf_tagline", "Book 1 is what I built, Book 2 is what I sell.")
    cta = site.get("cta", "")
    cta_link = site.get("cta_link", "04-engage.html")
    cta_html = ('%s <a href="%s">Engage →</a>' % (esc(cta), esc(cta_link))) if cta else ""
    css = page_css(pal)
    stamp = datetime.date.today().isoformat()
    pages = []
    for p in pages_src:
        slug = os.path.splitext(os.path.basename(p))[0]
        if slug == "TEMPLATE-page":
            continue
        title, fields, body = parse_md(p, receipts, "")
        pages.append({"slug": slug, "title": title or fields.get("title") or slug,
                      "fields": fields, "body": body})
    m = len(pages)
    svg_dir = "assets/books/consultancy"
    for i, pg in enumerate(pages):
        n = i + 1
        svg = ""
        svg_path = os.path.join(svg_dir, pg["slug"] + ".svg")
        if os.path.exists(svg_path):
            svg = '<img src="/%s/%s.svg" alt="Chapter header: %s">' % (svg_dir, pg["slug"], esc(pg["title"]))
        prev = ('<a href="%s.html">← %s</a>' % (pages[i-1]["slug"], pages[i-1]["title"])) if i else "<span></span>"
        nxt = ('<a href="%s.html">%s →</a>' % (pages[i+1]["slug"], pages[i+1]["title"])) if i < m - 1 else "<span></span>"
        out = PAGE_TMPL.format(title=esc(pg["title"]), css=css, tagline=esc(tagline),
                               svg=svg, buy=buy_block(pg["fields"], receipts),
                               body=pg["body"], cta=cta_html, prev=prev, next=nxt, n=n, m=m, stamp=stamp)
        open(os.path.join(book_dir, pg["slug"] + ".html"), "w", encoding="utf-8").write(out)
        print("OK  %s/%s.html  (page %d of %d%s)" % (book_dir, pg["slug"], n, m,
              ", buy block" if pg["fields"].get("price") else ""))
    rows = "\n".join(
        '<tr><td class="pg">Page %d</td><td><a href="%s.html">%s</a></td></tr>' % (i + 1, pg["slug"], esc(pg["title"]))
        for i, pg in enumerate(pages))
    cover_svg = '<img src="/%s/cover.svg" alt="Book 2 cover">' % svg_dir if os.path.exists(os.path.join(svg_dir, "cover.svg")) else ""
    open(os.path.join(book_dir, "index.html"), "w", encoding="utf-8").write(
        COVER_TMPL.format(css=css, svg=cover_svg, tagline=esc(tagline), rows=rows, m=m, stamp=stamp))
    print("OK  %s/index.html  (cover + TOC, %d pages)" % (book_dir, m))
    build_shelf(book_dir, pal, tagline, stamp)
    print("BUILT: %d pages, numbers computed, buy blocks rendered, shelf reconciled" % m)

if __name__ == "__main__":
    main()
