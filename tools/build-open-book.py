import os, glob, time, importlib.machinery, importlib.util
ld = importlib.machinery.SourceFileLoader("bb", "tools/build-book.py")
sp = importlib.util.spec_from_loader("bb", ld)
bb = importlib.util.module_from_spec(sp)
ld.exec_module(bb)
esc = getattr(bb, "esc")
load_json = getattr(bb, "load_json")
parse_md = getattr(bb, "parse_md")
page_css = getattr(bb, "page" + "_css")
buy_block = getattr(bb, "buy" + "_block")
book_dir = "books/consultancy"
svg_dir = "assets/books/consultancy"
site = load_json(book_dir + "/site.json", {})
receipts = load_json(book_dir + "/receipts.json", {})
pal = {"ink": site.get("ink", "#1a1a2e"), "accent": site.get("accent", "#7c2d12"), "accent2": site.get("accent2", "#8b6f3d"), "bg": site.get("bg", "#faf9f7"), "rule": site.get("rule", "#d6d3d1")}
tagline = site.get("shelf_tagline", "Book 1 is what I built, Book 2 is what I sell.")
cta = site.get("cta", "")
cta_link = site.get("cta_link", "04-engage.html")
cta_html = (esc(cta) + ' <a href="' + esc(cta_link) + '">Engage</a>') if cta else ""
css = page_css(pal)
stamp = time.strftime("%Y-%m-%d")
NL = chr(10)
full = "A Mirror of My Becoming&trade; The Consultancy"
host = "qaevelyn" + chr(46) + "github" + chr(46) + "io"
url = "https://" + host + "/books/consultancy/"
shown = host + "/books/consultancy/"
files = [f for f in sorted(glob.glob(book_dir + "/pages/*.md")) if "TEMPLATE-page" not in f]
parsed = [parse_md(f, receipts, "") for f in files]
slug = lambda f: os.path.splitext(os.path.basename(f))[0]
pages = [{"slug": slug(f), "title": (r[0] or r[1].get("title") or slug(f)), "fields": r[1], "body": r[2]} for f, r in zip(files, parsed)]
m = len(pages)
cover_img = ('<img src="/' + svg_dir + '/cover.svg" alt="Cover of ' + full + '">') if os.path.exists(svg_dir + "/cover.svg") else ""
art = lambda pg: ('<img src="/' + svg_dir + '/' + pg["slug"] + '.svg" alt="Chapter header">') if os.path.exists(svg_dir + "/" + pg["slug"] + ".svg") else ""
front = '<div class="page cover">' + cover_img + '<h1>' + full + '</h1><p>' + esc(tagline) + '</p><p><strong>No lies (hallucinations) permitted.</strong></p><p>Companion to <a href="/lookbook.html">Book 1, The Record</a>.</p><p><a class="openbtn" href="#inside">Open the book</a></p></div>'
inner_left = '<div class="page center"><h2>Scan or visit</h2><p>Point your phone camera at the code below, or visit the link directly.</p><p><a href="' + url + '"><img src="/assets/qr-consultancy.png" width="220" height="220" alt="QR code linking to ' + full + ' at ' + shown + '"></a></p><p><a href="' + url + '">' + shown + '</a></p><p class="note">The QR code links to the live book. The web address is written out for screen readers and for anyone who prefers to type it.</p></div>'
inner_right = '<div class="page"><h2>The story of this book</h2><p><em>Book 1 is what I built, Book 2 is what I sell.</em></p><p><strong>No lies (hallucinations) permitted.</strong></p><p>Companion to <a href="/lookbook.html">Book 1, The Record</a>.</p><p>[STORY PLACEHOLDER: paste the story of the book here]</p></div>'
items = "".join(['<li><a href="#' + pg["slug"] + '">' + esc(pg["title"]) + '</a></li>' for pg in pages])
left1 = '<div class="page"><h2>Contents</h2><ol>' + items + '</ol></div>'
right1 = '<div class="page"><h2>How to use this book</h2><p>Press Next and Previous, or use the left and right arrow keys, to turn the pages. Pick any chapter from the contents, and press Cover to return to the front.</p><p>The toolbar at the foot of the screen offers Night mode, larger and smaller text, Read aloud, Focus mode, and jumps to the top and end.</p><p class="cta">' + cta_html + '</p></div>'
front = '<a class="cv-scene" href="#inside" aria-label="Open A Mirror of My Becoming The Consultancy"><div class="cv-book"><div class="cv-spine"><div class="cv-stripe s1"></div><div class="cv-stripe s2"></div><div class="cv-stripe s3"></div><div class="cv-stripe s4"></div><div class="cv-stripe s5"></div><div class="cv-spine-title">Evelyn Caro</div></div><div class="cv-fore"></div><div class="cv-top"></div><div class="cv-bottom"></div><div class="cv-front"><div class="cv-corner tl"></div><div class="cv-corner tr"></div><div class="cv-corner bl"></div><div class="cv-corner br"></div><div class="cv-title"><h1>A Mirror of My<br>Becoming&trade;<br>The Consultancy</h1></div><div class="cv-vol">Vol. II</div><div class="cv-prompt">Open to see the offers</div></div></div></a>'
book1 = front.replace('href="#inside"', 'href="/lookbook.html"').replace('Open A Mirror of My Becoming The Consultancy', 'Open A Mirror of My Becoming The Record').replace('The Consultancy</h1>', 'The Record</h1>').replace('Vol. II', 'Vol. I').replace('Open to see the offers', 'Open to see the work').replace('cv-front', 'cv-front cv-b1')
front = '<div class="cv-wall"><div class="cv-cord"></div><div class="cv-lamp"></div><div class="cv-bulb"></div><div class="cv-cone"></div><div class="cv-row">' + book1 + front + '</div></div>'
spreads = ['<div class="spread solo active" id="cover" role="region" aria-label="Cover">' + front + '</div>', '<div class="spread" id="inside" role="region" aria-label="Inside covers">' + inner_left + inner_right + '</div>', '<div class="spread" id="toc" role="region" aria-label="Contents">' + left1 + right1 + '</div>']
chapters = ['<div class="spread" id="' + pg["slug"] + '" role="region" aria-label="' + esc(pg["title"]) + '"><div class="page">' + art(pg) + '<h2>' + esc(pg["title"]) + '</h2>' + buy_block(pg["fields"], receipts) + '</div><div class="page">' + pg["body"] + '<p class="cta">' + cta_html + '</p><p class="note">Chapter ' + str(i + 1) + ' of ' + str(m) + '</p></div></div>' for i, pg in enumerate(pages)]
tmpl = open("/tmp/ob-template.html", encoding="utf-8").read(-1)
out = tmpl.replace("@@CSS@@", css).replace("@@TITLE@@", full).replace("@@SPREADS@@", NL.join(spreads + chapters).replace('</div><div class="page', '</div><div class="valley"></div><div class="page')).replace("@@STAMP@@", stamp)
open(book_dir + "/index.html", "w", encoding="utf-8").write(out)
print("OK open book written:", len(spreads + chapters), "spreads")
