#!/usr/bin/env python3
"""
build-book.py - Book 2 pagination engine (no dependencies, python3 stdlib only).

Reads:   books/consultancy/pages/NN-slug.md   (markdown, optional front matter: title)
Writes:  books/consultancy/NN-slug.html       (one shareable page per chapter)
         books/consultancy/index.html         (cover + table of contents, computed)

Page numbers are COMPUTED from the NN- prefix sort order - never hand-typed,
so they always reconcile. Each page gets "Page N of M" and prev/next nav.
Run from the repo root:  python3 tools/build-book.py books/consultancy
"""
import os, re, sys, glob, html, datetime

def parse_md(path):
    """Return (title, body_html) from a markdown file with optional front matter."""
    raw = open(path, encoding="utf-8").read()
    title = None
    if raw.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", raw, re.S)
        if m:
            fm = m.group(1)
            t = re.search(r"^title:\s*[\"']?(.*?)[\"']?\s*$", fm, re.M)
            if t:
                title = t.group(1)
            raw = raw[m.end():]
    return title, md_to_html(raw.strip())

def md_to_html(md):
    """Minimal markdown -> HTML: headings, lists, blockquotes, bold, italics, links, code."""
    out, in_list, list_tag = [], None, None
    def close_list():
        if in_list:
            out.append("</%s>" % in_list)
    for line in md.split("\n"):
        stripped = line.strip()
        if not stripped:
            close_list()
            in_list = None
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            close_list(); in_list = None
            lvl = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl))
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

PAGE_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Book 2 — The Consultancy</title>
<style>
:root {{ --ink: #1a1a2e; --accent: #7c2d12; --rule: #d6d3d1; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #faf9f7; color: var(--ink);
  font: 18px/1.65 Georgia, 'Times New Roman', serif; }}
main {{ max-width: 42rem; margin: 0 auto; padding: clamp(1.5rem, 5vw, 4rem) clamp(1rem, 4vw, 2rem) 3rem; }}
h1 {{ font-size: clamp(1.8rem, 6vw, 2.6rem); line-height: 1.2; color: var(--accent); }}
h2 {{ font-size: clamp(1.4rem, 4.5vw, 1.9rem); margin-top: 2.2em; }}
h3 {{ font-size: 1.15rem; }}
a {{ color: var(--accent); }}
blockquote {{ border-left: 3px solid var(--accent); margin: 1.5em 0; padding: 0.2em 1.2em; color: #57534e; }}
code {{ background: #f5f5f4; padding: 0.15em 0.4em; border-radius: 4px; font-size: 0.9em; }}
nav.pager {{ display: flex; justify-content: space-between; gap: 1rem; margin-top: 3rem;
  border-top: 1px solid var(--rule); padding-top: 1.2rem; }}
.pageno {{ text-align: center; color: #78716c; font-size: 0.85rem;
  font-family: system-ui, sans-serif; margin-top: 1.5rem; }}
.bookmark {{ font-family: system-ui, sans-serif; font-size: 0.85rem; color: #57534e;
  border: 1px solid var(--rule); border-radius: 8px; padding: 0.4rem 0.8rem;
  display: inline-block; margin-bottom: 2rem; }}
@media print {{ nav.pager, .bookmark {{ display: none; }} }}
</style>
</head>
<body>
<main>
<p class="bookmark"><a href="./">Book 2 — The Consultancy</a> · <em>Three offers. One standard. No hallucinations permitted.</em></p>
<h1>{title}</h1>
{body}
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
<style>
:root {{ --ink: #1a1a2e; --accent: #7c2d12; --rule: #d6d3d1; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #faf9f7; color: var(--ink);
  font: 18px/1.65 Georgia, 'Times New Roman', serif; }}
main {{ max-width: 46rem; margin: 0 auto; padding: clamp(2rem, 6vw, 5rem) clamp(1rem, 4vw, 2rem) 3rem; }}
h1 {{ font-size: clamp(2.2rem, 8vw, 3.4rem); color: var(--accent); line-height: 1.15; }}
a {{ color: var(--accent); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
table {{ width: 100%; border-collapse: collapse; }}
td {{ border-top: 1px solid var(--rule); padding: 0.9rem 0.2rem; vertical-align: top; }}
td.pg {{ white-space: nowrap; color: #78716c; font-family: system-ui, sans-serif;
  font-size: 0.85rem; padding-right: 1rem; }}
.intro {{ font-size: 1.1rem; color: #57534e; }}
@media print {{ .pageno {{ display: none; }} }}
</style>
</head>
<body>
<main>
<h1>Book 2 — The Consultancy</h1>
<p class="intro">Three offers. One standard. No cloud required. No hallucinations permitted.</p>
<table>
{rows}
</table>
<p class="pageno">{m} pages · page numbers computed from the source files · built {stamp}</p>
</main>
</body>
</html>
"""

def main():
    book_dir = sys.argv[1] if len(sys.argv) > 1 else "books/consultancy"
    pages_src = sorted(glob.glob(os.path.join(book_dir, "pages", "*.md")))
    if not pages_src:
        sys.exit("NO PAGES: %s/pages/ has no .md files - create them (see TEMPLATE-page.md)" % book_dir)
    pages = []
    for p in pages_src:
        slug = os.path.splitext(os.path.basename(p))[0]
        title, body = parse_md(p)
        pages.append({"slug": slug, "title": title or slug, "body": body})
    m = len(pages)
    stamp = datetime.date.today().isoformat()
    nav = []
    for i, pg in enumerate(pages):
        n = i + 1
        prev = ('<a href="%s.html">← %s</a>' % (pages[i-1]["slug"], pages[i-1]["title"])) if i else "<span></span>"
        nxt = ('<a href="%s.html">%s →</a>' % (pages[i+1]["slug"], pages[i+1]["title"])) if i < m - 1 else "<span></span>"
        out = PAGE_TMPL.format(title=pg["title"], body=pg["body"], prev=prev, next=nxt, n=n, m=m, stamp=stamp)
        dst = os.path.join(book_dir, pg["slug"] + ".html")
        open(dst, "w", encoding="utf-8").write(out)
        nav.append('<a href="%s.html">%s</a>' % (pg["slug"], pg["title"]))
        print("OK  %s  (page %d of %d)" % (dst, n, m))
    rows = "\n".join(
        '<tr><td class="pg">Page %d</td><td><a href="%s.html">%s</a></td></tr>' % (i + 1, pg["slug"], pg["title"])
        for i, pg in enumerate(pages))
    open(os.path.join(book_dir, "index.html"), "w", encoding="utf-8").write(
        COVER_TMPL.format(rows=rows, m=m, stamp=stamp))
    print("OK  %s/index.html  (cover + TOC, %d pages)" % (book_dir, m))
    print("BUILT: %d pages, numbers computed, index reconciled" % m)

if __name__ == "__main__":
    main()
