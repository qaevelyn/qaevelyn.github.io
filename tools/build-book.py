#!/usr/bin/env python3
"""
build-book.py - Book 2 pagination engine (no dependencies, python3 stdlib only).

Reads:   books/consultancy/pages/NN-slug.md   (markdown + optional front matter)
Writes:  books/consultancy/NN-slug.html       (one shareable page per chapter)
         books/consultancy/index.html         (the flip-book cover: plate, the
                                               above-the-door lamp shingle, QR +
                                               story, contents)

Cycle C11 (2026-12-28, owner order):
  1. The index is again the owner-approved flip-book (the 2026-12-18/20 design),
     now generated HERE so the [automated] pagination job can never regress it.
  2. The lamp is the above-the-door lamp, bigger and better: it hangs over the
     doorway and its light falls only on Volume II. It is the shingle.
  3. Chapter pages mirror Book 1 inside: Georgia idiom, leather-and-gold accents,
     persistent links, night palette, and the full reader toolbar - night mode,
     text size, read aloud, focus mode, top, end - plus click-to-magnify on every
     svg and img, and arrow-key paging. (Book 1 accessibility kit, Book 2 pages.)
  4. Markdown paragraphs are joined per blank line - no more mid-sentence <p> splits.

Page numbers are COMPUTED from the NN- prefix sort order - never hand-typed.

Storefront fields (front matter, all optional - empty renders nothing):
  title, status, for, you_hand_over, you_receive, scope, price,
  receipts (comma-separated ids from receipts.json), sample (path or URL),
  toc_desc (one-line description used by the cover contents spread)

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
    """Minimal markdown -> HTML: headings, lists, blockquotes, paragraphs joined
    across wrapped lines (a paragraph ends at a blank line, not at a line end)."""
    out = []
    para = []

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            del para[:]

    def close_list(state):
        if state[0]:
            out.append("</%s>" % state[0])
            state[0] = None

    state = [None]
    for line in md.split("\n"):
        stripped = line.strip()
        if not stripped:
            flush_para()
            close_list(state)
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            flush_para(); close_list(state)
            out.append("<h%d>%s</h%d>" % (len(m.group(1)), inline(m.group(2)), len(m.group(1))))
            continue
        m = re.match(r"^[-*]\s+(.*)$", stripped)
        if m:
            flush_para()
            if state[0] != "ul":
                close_list(state); out.append("<ul>"); state[0] = "ul"
            out.append("<li>%s</li>" % inline(m.group(1)))
            continue
        m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m:
            flush_para()
            if state[0] != "ol":
                close_list(state); out.append("<ol>"); state[0] = "ol"
            out.append("<li>%s</li>" % inline(m.group(1)))
            continue
        if stripped.startswith(">"):
            flush_para(); close_list(state)
            out.append("<blockquote>%s</blockquote>" % inline(stripped.lstrip("> ")))
            continue
        close_list(state)
        para.append(stripped)
    flush_para()
    close_list(state)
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
@media print { nav.pager, .bookmark, #b2bar, #b2zoom, #b2theme { display: none; } }
""" % pal

# C11 interior mirror: Book 1 idiom + accessibility kit, appended verbatim (no % placeholders).
EXTRA_CSS = """
/* C11: links stay visible - persistent underline, book-1 link color on hover */
main a { text-decoration: underline; text-underline-offset: 2px; }
main a:hover { color: #5f4a28; }
/* C11: leather-and-gold pager links, ported from Book 1's pill nav */
nav.pager a { display: inline-block; border: 1px solid #4a3315; border-radius: 3px;
  padding: 0.45rem 1.1rem; color: #f5e6d3; text-decoration: none; text-shadow: 0 -1px 1px rgba(0,0,0,0.5);
  background: linear-gradient(180deg, #b8924a 0%, #8a6b2e 45%, #5a4320 100%);
  box-shadow: inset 0 1px 0 rgba(245,230,211,0.45), inset 0 -2px 4px rgba(0,0,0,0.6), 0 4px 12px rgba(0,0,0,0.35);
  font-family: Georgia, serif; letter-spacing: 0.04em; transition: box-shadow 0.2s, filter 0.2s; }
nav.pager a:hover { box-shadow: inset 0 1px 0 rgba(245,230,211,0.5), inset 0 -2px 4px rgba(0,0,0,0.5),
  0 6px 16px rgba(0,0,0,0.5), 0 0 20px rgba(212,182,112,0.3); }
/* C11: night palette - Book 1's dark study */
body.b2night { background: #1c1610; color: #e8ddc8; }
body.b2night main a { color: #d4b670; }
body.b2night main a:hover { color: #f5e6d3; }
body.b2night h1 { color: #d4b670; }
body.b2night blockquote { color: #c9bfa9; }
body.b2night code { background: #241c12; color: #e8ddc8; }
body.b2night header.chapter img { border-color: #4a3a24; }
body.b2night .buy { background: #241c12; border-color: #d4b670; }
body.b2night .status { background: #8a6b2e; }
body.b2night table.offer td { border-top-color: #4a3a24; }
body.b2night p.cta, body.b2night .pageno, body.b2night .bookmark { color: #b9b3a6; }
body.b2night .bookmark { border-color: #4a3a24; }
/* C11: reader toolbar + magnifier (the Book 1 accessibility kit) */
#b2bar { position: fixed; bottom: 0.6rem; left: 50%; transform: translateX(-50%); z-index: 9990;
  display: flex; flex-wrap: wrap; justify-content: center; gap: 0.4rem; max-width: 96vw;
  font-family: Georgia, 'Times New Roman', serif; }
#b2bar button { border: 1px solid #8b6f3d; background: #fffdf8; color: #2c1810; cursor: pointer;
  border-radius: 999px; padding: 0.42rem 0.95rem; font: inherit; font-size: 0.88rem; }
#b2bar button:hover { background: #f5e6d3; }
body.b2night #b2bar button { background: #241c12; color: #e8ddc8; border-color: #d4b670; }
body.b2focus :is(p,li,h2,h3):not(:hover) { opacity: 0.25; transition: opacity .25s; }
#b2zoom { position: fixed; inset: 0; z-index: 9999; background: rgba(20,16,12,0.92); display: none;
  overflow: auto; padding: 4vh 4vw; cursor: zoom-out; }
#b2zoom.on { display: block; }
#b2zoom > div { transform: scale(2.4); transform-origin: top center; width: max-content; margin: 0 auto; }
#b2zoom svg, #b2zoom img { max-width: none !important; }
#b2theme { position: fixed; top: 1.4rem; right: 1.4rem; width: 50px; height: 50px; border-radius: 50%;
  background: #f5e6d3; border: 1px solid #8b6f3d; font-size: 1.4rem; cursor: pointer; z-index: 9991; }
body.b2night #b2theme { background: #241c12; }
@media (max-width: 640px) { #b2theme { top: 0.7rem; right: 0.7rem; width: 44px; height: 44px; } }
"""

READER_JS = """
(function () {
  var d = document, root = d.documentElement;
  var fs = 100;
  try { fs = parseInt(localStorage.getItem('b2fs') || '100', 10); } catch (e) {}
  root.style.fontSize = fs + '%';
  function bump(n) { fs = Math.min(170, Math.max(70, fs + n)); root.style.fontSize = fs + '%';
    try { localStorage.setItem('b2fs', String(fs)); } catch (e) {} }
  var speaking = false;
  function stopRead() { try { speechSynthesis.cancel(); } catch (e) {} speaking = false;
    var b = d.getElementById('b2read'); if (b) b.textContent = 'Read aloud'; }
  d.getElementById('b2small').onclick = function () { bump(-10); };
  d.getElementById('b2big').onclick = function () { bump(10); };
  d.getElementById('b2read').onclick = function () {
    if (speaking) { stopRead(); return; }
    var m = d.querySelector('main') || d.body;
    var t = (m.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 6000);
    try { speechSynthesis.cancel(); speechSynthesis.speak(new SpeechSynthesisUtterance(t));
      speaking = true; d.getElementById('b2read').textContent = 'Stop reading'; } catch (e) {}
  };
  d.getElementById('b2focus').onclick = function () { d.body.classList.toggle('b2focus'); };
  d.getElementById('b2top').onclick = function () { window.scrollTo({ top: 0, behavior: 'smooth' }); };
  d.getElementById('b2end').onclick = function () {
    window.scrollTo({ top: d.body.scrollHeight, behavior: 'smooth' }); };
  var th = d.getElementById('b2theme');
  if (th) th.onclick = function () { d.body.classList.toggle('b2night');
    this.textContent = d.body.classList.contains('b2night') ? '\\u2600\\uFE0F' : '\\uD83C\\uDF19'; };
  var z = d.getElementById('b2zoom');
  function magnify(el) {
    z.innerHTML = ''; var c = el.cloneNode(true);
    if (c.tagName && c.tagName.toLowerCase() === 'img') { c.style.maxWidth = 'none'; c.style.width = 'auto'; }
    var w = d.createElement('div'); w.appendChild(c); z.appendChild(w); z.classList.add('on'); }
  z.onclick = function () { z.classList.remove('on'); z.innerHTML = ''; };
  var zone = d.querySelector('main') || d.body;
  zone.querySelectorAll('svg,img').forEach(function (el) {
    if (el.closest('#b2bar')) return;
    el.style.cursor = 'zoom-in';
    el.addEventListener('click', function (ev) { ev.stopPropagation(); magnify(el); });
  });
  var pager = d.querySelectorAll('nav.pager a');
  d.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft' && pager[0]) pager[0].click();
    if (e.key === 'ArrowRight' && pager[1]) pager[1].click();
  });
  window.addEventListener('beforeunload', stopRead);
})();
"""

PAGE_TMPL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ — Book 2 — The Consultancy</title>
<style>@@CSS@@</style>
</head>
<body>
<button id="b2theme" title="Day / night" aria-label="Toggle day and night">🌙</button>
<main>
<p class="bookmark"><a href="./">Book 2 — The Consultancy</a> · <em>@@TAGLINE@@</em></p>
<header class="chapter">@@SVG@@</header>
<h1>@@TITLE@@</h1>
@@BUY@@
@@BODY@@
<p class="cta">@@CTA@@</p>
<nav class="pager"><span>@@PREV@@</span><span style="margin-left:auto">@@NEXT@@</span></nav>
<p class="pageno">Page @@N@@ of @@M@@ · built @@STAMP@@</p>
</main>
<div id="b2bar" role="toolbar" aria-label="Reader tools">
<button id="b2small" title="Smaller text">A−</button>
<button id="b2big" title="Bigger text">A+</button>
<button id="b2read" title="Read the page aloud">Read aloud</button>
<button id="b2focus" title="Focus mode">Focus mode</button>
<button id="b2top" title="Go to top">Top</button>
<button id="b2end" title="Go to end">End</button>
</div>
<div id="b2zoom" title="Click to close"></div>
<script id="b2reader-js">@@READER_JS@@</script>
</body>
</html>
"""

# The above-the-door lamp: mounted over the lintel, light falls only through the
# doorway, and inside that doorway stands one volume - Volume II. The shingle.
LAMP_SVG = """<svg id="b2lamp" viewBox="0 0 440 560" width="100%" style="max-width:430px" role="img"
aria-label="An above-the-door lamp hangs over the doorway of the consultancy; its light falls only on Volume II standing inside the door - the shingle that says the shop is open">
<defs>
<linearGradient id="b2shade" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#f0d9a6"/><stop offset="0.55" stop-color="#c49a44"/><stop offset="1" stop-color="#8f6d2c"/>
</linearGradient>
<linearGradient id="b2plate" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#2e2740"/><stop offset="0.55" stop-color="#23233d"/><stop offset="1" stop-color="#191930"/>
</linearGradient>
<linearGradient id="b2cone" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ffeecf" stop-opacity="0.92"/>
<stop offset="0.62" stop-color="#f9e9c8" stop-opacity="0.45"/>
<stop offset="1" stop-color="#f5e6d3" stop-opacity="0.16"/>
</linearGradient>
<filter id="b2soft" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="b2soft2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
<clipPath id="b2door"><rect x="92" y="140" width="256" height="382"/></clipPath>
</defs>
<rect x="188" y="0" width="64" height="10" rx="3" fill="#8f6d2c"/>
<line x1="220" y1="10" x2="220" y2="44" stroke="#b98f3e" stroke-width="4"/>
<path d="M80 44 L360 44 L326 122 L114 122 Z" fill="url(#b2shade)"/>
<path d="M88 48 L352 48 L344 64 L96 64 Z" fill="#f7e3b2" opacity="0.55"/>
<ellipse cx="220" cy="126" rx="104" ry="11" fill="#fff8ea" filter="url(#b2soft)"/>
<line x1="66" y1="132" x2="374" y2="132" stroke="#8b6f3d" stroke-width="10" stroke-linecap="round"/>
<line x1="88" y1="132" x2="88" y2="522" stroke="#8b6f3d" stroke-width="8" stroke-linecap="round"/>
<line x1="352" y1="132" x2="352" y2="522" stroke="#8b6f3d" stroke-width="8" stroke-linecap="round"/>
<polygon points="146,124 294,124 404,524 36,524" fill="url(#b2cone)" filter="url(#b2soft)" clip-path="url(#b2door)"/>
<ellipse cx="220" cy="500" rx="124" ry="16" fill="#f5e6d3" opacity="0.34" filter="url(#b2soft)" clip-path="url(#b2door)"/>
<ellipse cx="220" cy="502" rx="128" ry="12" fill="#2c1810" opacity="0.16" filter="url(#b2soft2)"/>
<rect x="120" y="278" width="200" height="224" rx="6" fill="url(#b2plate)" stroke="#8b6f3d" stroke-width="3"/>
<rect x="130" y="288" width="180" height="204" rx="3" fill="none" stroke="#d4b670" stroke-width="1" opacity="0.7"/>
<rect x="122" y="280" width="196" height="42" rx="6" fill="#fff8ea" opacity="0.10"/>
<text x="220" y="318" text-anchor="middle" font-family="Georgia, serif" font-size="7.5" letter-spacing="1.2" fill="#d4b670">A MIRROR OF MY BECOMING™</text>
<text x="220" y="358" text-anchor="middle" font-family="Georgia, serif" font-size="22" letter-spacing="2" fill="#f5e6d3">THE</text>
<text x="220" y="388" text-anchor="middle" font-family="Georgia, serif" font-size="22" letter-spacing="2" fill="#f5e6d3">CONSULTANCY</text>
<text x="220" y="420" text-anchor="middle" font-family="Georgia, serif" font-size="10" letter-spacing="4" fill="#d4b670">VOL. II</text>
<text x="220" y="450" text-anchor="middle" font-family="Georgia, serif" font-size="9.5" letter-spacing="3" fill="#d4b670">EVELYN CARO</text>
</svg>"""

# The flip-book cover, owner-approved design (cycles 9/10), now generated by this
# builder so the automated pagination job preserves it.
COVER_TMPL = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Book 2 — The Consultancy | A Mirror of My Becoming™</title>
<style>
@@PAGE_CSS@@
html { font-size:100%; }
* { box-sizing:border-box; }
body { margin:0; font-family:Georgia,'Times New Roman',serif; background:#2c1810; color:#f5e6d3;
  min-height:100vh; display:flex; flex-direction:column; align-items:center; justify-content:center;
  padding:2rem 1rem 6rem; }
img { max-width:100%; height:auto; }
.book { width:min(1060px,96vw); position:relative; }
.spread { display:none; position:relative; border-radius:8px; overflow:hidden;
  box-shadow:0 26px 70px rgba(0,0,0,0.65); }
.spread.active { display:grid; grid-template-columns:1fr 1fr; }
.spread .page { background:#fffdf8; color:#2c1810; padding:2.4rem 2.2rem 3.2rem; position:relative;
  min-height:540px; }
.spread .page.left { border-right:1px solid rgba(44,24,16,0.12); }
.valley { position:absolute; left:50%; top:0; bottom:0; width:70px; transform:translateX(-50%);
  background:linear-gradient(90deg, rgba(120,80,40,0) 0%, rgba(120,80,40,0.16) 50%, rgba(120,80,40,0) 100%);
  pointer-events:none; z-index:5; }
.folio { position:absolute; left:2.2rem; right:2.2rem; bottom:0.85rem; display:flex;
  justify-content:space-between; font-size:0.8rem; color:#78716c; }
.folio a { color:#2c1810; text-decoration:none; font-variant:small-caps; letter-spacing:0.09em;
  border-bottom:1px solid rgba(44,24,16,0.4); cursor:pointer; }
.folio a:hover { border-bottom-color:rgba(44,24,16,0.85); }
.cover-plate { height:calc(100% - 2.2rem); border:3px solid #8b6f3d; outline:1px solid rgba(212,182,112,0.55);
  outline-offset:-10px; border-radius:4px; background:linear-gradient(160deg,#2e2740 0%,#23233d 55%,#191930 100%);
  display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center;
  padding:2rem 1.4rem; box-shadow:inset 0 0 60px rgba(212,182,112,0.14), 0 0 46px rgba(245,230,211,0.16); }
.cv-series { font-size:clamp(0.8rem,1.5vw,1.05rem); letter-spacing:0.32em; color:#d4b670; margin:0 0 0.9rem; }
.cv-rule { width:52%; border:none; border-top:1px solid rgba(212,182,112,0.5); margin:0 0 1.6rem; }
.cv-title { font-size:clamp(1.9rem,4.6vw,3.3rem); letter-spacing:0.14em; line-height:1.22; color:#f5e6d3;
  margin:0 0 1.5rem; font-weight:400; text-shadow:0 0 26px rgba(245,230,211,0.28); }
.cv-vol { letter-spacing:0.5em; color:#d4b670; font-size:clamp(0.85rem,1.6vw,1.05rem); margin:0 0 2.4rem; }
.cv-author { letter-spacing:0.34em; color:#d4b670; font-size:clamp(0.75rem,1.4vw,0.95rem); margin:0 0 1.8rem; }
.cv-tag { font-style:italic; color:rgba(212,182,112,0.85); font-size:0.92rem; margin:0; }
.inside-cover { display:flex; flex-direction:column; align-items:center; text-align:center; gap:0.7rem;
  height:100%; justify-content:center; }
.lamp-cap { color:#8b6f3d; font-style:italic; font-size:1.05rem; margin:0.2rem 0 0; }
.shingle { font-variant:small-caps; letter-spacing:0.16em; color:#8b6f3d; font-size:1.1rem; margin:0.9rem 0 0.2rem; }
.notice { font-size:0.85rem; color:#78716c; font-style:italic; max-width:34ch; margin:0.6rem auto 0.4rem; }
.begin { border:1px solid #8b6f3d; background:#fffdf8; color:#2c1810; border-radius:999px;
  padding:0.5rem 1.4rem; font:inherit; cursor:pointer; }
.begin:hover { background:#f5e6d3; }
.page h2 { font-size:1.7rem; font-weight:400; margin:0 0 1.2rem; color:#2c1810;
  border-bottom:1px solid #e7dbc4; padding-bottom:0.4rem; }
.qr-page { display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; height:100%; }
.qr-heading { font-size:1.6rem; font-weight:400; margin:0 0 0.6rem; color:#8b6f3d; border-bottom:none; }
.qr-wrap { border:1px solid #e7dbc4; padding:12px; background:#fff; border-radius:6px; display:inline-block;
  box-shadow:0 8px 18px rgba(44,24,16,0.18); }
.qr-wrap img { width:230px; height:230px; display:block; }
.qr-subtitle { font-size:0.88rem; color:#78716c; margin:0.8rem auto 0; max-width:30ch; }
.story p { line-height:1.65; margin:0 0 0.9rem; }
.toc-list { list-style:none; padding:0; margin:0.4rem 0 0; }
.toc-list li { border-top:1px solid #e7dbc4; padding:0.62rem 0.15rem; font-size:1.01rem; }
.toc-list li:first-child { border-top:none; }
.toc-list a { color:#2c1810; text-decoration:none; }
.toc-list a:hover { color:#8b6f3d; text-decoration:underline; }
.colophon { font-size:0.85rem; color:#78716c; text-align:center; margin-top:1.2rem; }
.nav-wrapper { margin-top:0.9rem; display:flex; justify-content:center; align-items:center; gap:1rem; flex-wrap:wrap; padding:0 0.5rem; }
.nav-wrapper button { padding:1.2rem 3rem; border-radius:3px; color:#f5e6d3; border:1px solid #4a3315;
  background:
    radial-gradient(circle at 30% 30%, #f5e0a8 0%, #c9a355 25%, #8a6b2e 55%, #4a3315 85%, #2a1a08 100%) 12px 12px / 12px 12px no-repeat,
    radial-gradient(circle at 30% 30%, #f5e0a8 0%, #c9a355 25%, #8a6b2e 55%, #4a3315 85%, #2a1a08 100%) calc(100% - 12px) 12px / 12px 12px no-repeat,
    radial-gradient(circle at 30% 30%, #f5e0a8 0%, #c9a355 25%, #8a6b2e 55%, #4a3315 85%, #2a1a08 100%) 12px calc(100% - 12px) / 12px 12px no-repeat,
    radial-gradient(circle at 30% 30%, #f5e0a8 0%, #c9a355 25%, #8a6b2e 55%, #4a3315 85%, #2a1a08 100%) calc(100% - 12px) calc(100% - 12px) / 12px 12px no-repeat,
    linear-gradient(180deg, #b8924a 0%, #8a6b2e 45%, #5a4320 100%) center / 100% 100% no-repeat;
  box-shadow: inset 0 1px 0 rgba(245,230,211,0.45), inset 0 -2px 4px rgba(0,0,0,0.6), 0 4px 12px rgba(0,0,0,0.55);
  font-family: Georgia, serif; font-weight:700; letter-spacing:0.08em; font-size:1.05rem;
  text-shadow: 0 -1px 1px rgba(0,0,0,0.5), 0 1px 0 rgba(245,230,211,0.15);
  cursor:pointer; transition: box-shadow 0.2s, filter 0.2s; }
.nav-wrapper button:disabled { opacity:0.45; cursor:not-allowed; filter:grayscale(0.4); }
.nav-wrapper button:hover:not(:disabled) { box-shadow: inset 0 1px 0 rgba(245,230,211,0.5),
  inset 0 -2px 4px rgba(0,0,0,0.5), 0 6px 16px rgba(0,0,0,0.7), 0 0 20px rgba(212,182,112,0.3); }
.nav-toc { color:#d4b670; font-family:Georgia, serif; font-variant:small-caps; letter-spacing:0.09em;
  font-size:1rem; text-decoration:none; border-bottom:1px solid rgba(212,182,112,0.4); padding-bottom:1px; cursor:pointer; }
.nav-toc:hover { border-bottom-color:#f5e6d3; }
.return-home { margin-top:1rem; text-align:center; }
.return-home a { color:#f5e6d3; text-decoration:none; font-size:0.95rem; letter-spacing:0.03em; }
.return-home a:hover { text-decoration:underline; }
.theme-toggle { position:fixed; top:1.4rem; right:1.4rem; width:50px; height:50px; border-radius:50%;
  background:#f5e6d3; border:none; font-size:1.4rem; cursor:pointer; z-index:100; }
body.dark-mode .spread .page { background:#1a1a2e; color:#e8e8e8; }
body.dark-mode .folio a, body.dark-mode .page h2, body.dark-mode .toc-list a { color:#e8e8e8; }
body.dark-mode .folio a { border-bottom-color:rgba(232,232,232,0.4); }
body.dark-mode .notice, body.dark-mode .colophon, body.dark-mode .folio { color:#b9b3a6; }
body.dark-mode .begin, body.dark-mode .qr-wrap { background:#141020; color:#e8e8e8; border-color:#4a3a24; }
body.b2night .spread .page { background:#1c1610; color:#e8ddc8; }
body.b2focus :is(p,li,h2,h3):not(:hover) { opacity:0.25; transition:opacity .25s; }
.story a, .notice a, .colophon a { color:#8b6f3d; text-decoration:underline; text-underline-offset:2px; }
.story a:hover, .notice a:hover, .colophon a:hover { color:#5f4a28; }
body.dark-mode .story a, body.dark-mode .notice a, body.dark-mode .colophon a { color:#d4b670; }
@media (max-width:760px) {
  body { padding:1rem 0.6rem 6.5rem; }
  .spread.active { grid-template-columns:1fr; }
  .spread .page { min-height:auto; padding:1.7rem 1.4rem 3rem; }
  .spread .page.left { border-right:none; }
  .valley { display:none; }
  .theme-toggle { top:0.7rem; right:0.7rem; width:44px; height:44px; }
}
</style></head>
<body>
<button class="theme-toggle" id="b2theme" title="Day / night" aria-label="Toggle day and night">🌙</button>
<div class="book" id="b2book">
<div class="spread active" data-spread="0"><div class="page left">
<div class="cover-plate">
<p class="cv-series">A MIRROR OF MY BECOMING™</p>
<hr class="cv-rule">
<h1 class="cv-title">THE<br>CONSULTANCY</h1>
<p class="cv-vol">VOL. II</p>
<p class="cv-author">EVELYN CARO</p>
<p class="cv-tag">Open to see the offers</p>
</div>
<div class="folio"><span class="folio-num">i</span><a href="#toc" data-go="2">Contents</a></div>
</div>
<div class="page right">
<div class="inside-cover">
@@LAMP_SVG@@
<p class="shingle">The lamp is on — open for business</p>
<p class="lamp-cap">the light falls on one volume only — this one, this work</p>
<p class="notice">Under construction — scope and terms are current, pricing is by quote. The door opens: <a href="04-engage.html">how to engage</a>.</p>
<button class="begin" data-go="1">Open the book →</button>
</div>
<div class="folio"><a href="#toc" data-go="2">Contents</a><span class="folio-num">1</span></div>
</div>
<div class="valley"></div>
</div>
<div class="spread" data-spread="1">
<div class="page left">
<div class="qr-page">
<h2 class="qr-heading">Inside cover</h2>
<div class="qr-wrap"><img src="../assets/qr-consultancy.svg" alt="QR code linking to Book 2 — The Consultancy" width="230" height="230"></div>
<p class="qr-subtitle">Scan to open this book on any device — the address travels with the page.</p>
</div>
<div class="folio"><span class="folio-num">ii</span><a data-go="2">Contents</a></div>
</div>
<div class="page right">
<h2>The story so far</h2>
<div class="story">
<p><strong>Book 1 is the record. Book 2 is the work you can buy.</strong></p>
<p>This book is the storefront. Three offers open from here: the EvidenceFlow™ RAG
audit of your AI system, the no-cloud archive build on your own hardware, and the
workshop that trains your team to run the verification loop themselves. Each carries
its scope and its terms on the page; pricing is by quote, and the receipt trail lives
one click away in Book 1.</p>
<p>Everything here is backed by the same rule the record runs on: claims get recomputed
against sources. If a page in this book says a thing happened, there is a receipt behind
it, and the receipt is one click away.</p>
</div>
<div class="folio"><a data-go="2">Contents</a><span class="folio-num">2</span></div>
</div>
<div class="valley"></div>
</div>
<div class="spread" data-spread="2" id="toc">
<div class="page left">
<h2>Contents</h2>
<ol class="toc-list">
@@TOC_ROWS@@
</ol>
<div class="folio"><span class="folio-num">iii</span><span>Book 2 — The Consultancy</span></div>
</div>
<div class="page right">
<p class="story" style="margin-top:0.4rem;">Every chapter opens as its own page with the full
reader tools — day and night, text size, read aloud, focus mode, and magnification on every
visual. Nothing here is gated: no email wall, no login, no tracking.</p>
<p class="colophon">Built @@STAMP@@ · <a href="https://qaevelyn.github.io/" style="color:inherit;">qaevelyn.github.io</a><br>
A Mirror of My Becoming™ · Vol. II — The Consultancy</p>
<div class="folio"><span>A Mirror of My Becoming™</span><span class="folio-num">3</span></div>
</div>
<div class="valley"></div>
</div>
</div>
<div class="nav-wrapper">
<button id="prevBtn" disabled aria-label="Previous page">← Previous</button>
<a class="nav-toc" data-go="2">Contents</a>
<button id="nextBtn" aria-label="Next page">Next →</button>
</div>
<p class="return-home"><a href="https://qaevelyn.github.io/">⌂ Back to the portfolio</a> · <a href="/lookbook.html">Book 1 — The Lookbook</a></p>
<script id="b2flip-js">
(function () {
  var d = document, spreads = [].slice.call(d.querySelectorAll('.spread')), i = 0;
  function go(n) { i = Math.max(0, Math.min(spreads.length - 1, n)); render(); }
  function render() {
    spreads.forEach(function (s, k) { s.classList.toggle('active', k === i); });
    d.getElementById('prevBtn').disabled = i === 0;
    d.getElementById('nextBtn').disabled = i === spreads.length - 1;
  }
  d.getElementById('prevBtn').addEventListener('click', function () { go(i - 1); });
  d.getElementById('nextBtn').addEventListener('click', function () { go(i + 1); });
  d.addEventListener('click', function (ev) {
    var t = ev.target.closest ? ev.target.closest('[data-go]') : null;
    if (t) { ev.preventDefault(); go(parseInt(t.getAttribute('data-go'), 10)); }
  });
  d.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') go(i - 1);
    if (e.key === 'ArrowRight') go(i + 1);
  });
  d.getElementById('b2theme').addEventListener('click', function () {
    d.body.classList.toggle('dark-mode');
    d.body.classList.toggle('b2night');
    this.textContent = d.body.classList.contains('dark-mode') ? '☀️' : '🌙';
  });
  render();
})();
</script>
<div id="b2bar" role="toolbar" aria-label="Reader tools">
<button id="b2small" title="Smaller text">A−</button>
<button id="b2big" title="Bigger text">A+</button>
<button id="b2read" title="Read the page aloud">Read aloud</button>
<button id="b2focus" title="Focus mode">Focus mode</button>
<button id="b2top" title="Go to top">Top</button>
<button id="b2end" title="Go to end">End</button>
</div>
<div id="b2zoom" title="Click to close"></div>
<script id="b2reader-js">@@READER_JS@@</script>
</body></html>
"""

# One-line chapter descriptions for the contents spread (owner-approved c10 wording).
TOC_DESC = {
    "01-open-gate": "why the consultancy exists and who it is for",
    "02-services": "the offers, scope and terms",
    "03-evidenceflow": "the method the work runs on",
    "04-engage": "how an engagement starts — IAM role, excerpts, or local build",
    "05-terms": "scope, confidentiality, and what you keep",
    "06-no-cloud-archive": "your corpus never has to leave your machine",
    "07-evidenceflow-audit": "the audit receipt, mapped to NIST AI RMF",
    "08-no-cloud-archive-service": "the local archive build, step by step",
    "09-workshop": "a day in the mirror — my AI use from waking to sleep, then yours",
}

def write(path, content):
    open(path, "w", encoding="utf-8").write(content)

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
    css = page_css(pal) + EXTRA_CSS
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
        html_out = (PAGE_TMPL
                    .replace("@@TITLE@@", esc(pg["title"]))
                    .replace("@@CSS@@", css)
                    .replace("@@TAGLINE@@", esc(tagline))
                    .replace("@@SVG@@", svg)
                    .replace("@@BUY@@", buy_block(pg["fields"], receipts))
                    .replace("@@BODY@@", pg["body"])
                    .replace("@@CTA@@", cta_html)
                    .replace("@@PREV@@", prev)
                    .replace("@@NEXT@@", nxt)
                    .replace("@@N@@", str(n))
                    .replace("@@M@@", str(m))
                    .replace("@@STAMP@@", stamp)
                    .replace("@@READER_JS@@", READER_JS))
        write(os.path.join(book_dir, pg["slug"] + ".html"), html_out)
        print("OK  %s/%s.html  (page %d of %d)" % (book_dir, pg["slug"], n, m))
    rows = []
    for i, pg in enumerate(pages):
        desc = pg["fields"].get("toc_desc", "").strip() or TOC_DESC.get(pg["slug"], "")
        line = '<li><a href="%s.html">%s</a>' % (pg["slug"], esc(pg["title"]))
        if desc:
            line += ' — <em>%s</em>' % esc(desc)
        line += '</li>'
        rows.append(line)
    cover_html = (COVER_TMPL
                  .replace("@@PAGE_CSS@@", css)
                  .replace("@@LAMP_SVG@@", LAMP_SVG)
                  .replace("@@TOC_ROWS@@", "\n".join(rows))
                  .replace("@@STAMP@@", stamp)
                  .replace("@@READER_JS@@", READER_JS))
    write(os.path.join(book_dir, "index.html"), cover_html)
    print("OK  %s/index.html  (flip-book cover: plate, above-the-door lamp, QR + story, contents)" % book_dir)
    print("BUILT: %d pages, numbers computed, reader tools on every page" % m)

if __name__ == "__main__":
    main()
