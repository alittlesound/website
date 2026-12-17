#!/usr/bin/env python3
"""Builds alittlesoundstudios.com from data/*.json into _site/.

    python3 build.py              the site as published (pretty URLs: /plugins/halo/)
    python3 build.py --preview    links point at index.html files, for viewing without a web server

Plug-ins live in data/plugins.json; site-wide settings in data/site.json. The pages need only the standard
library; the manual pages (manuals/*.md) also need Python-Markdown: pip install -r requirements.txt.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
PREVIEW = "--preview" in sys.argv

SITE = json.loads((ROOT / "data/site.json").read_text())
PLUGINS = json.loads((ROOT / "data/plugins.json").read_text())["plugins"]
CATS = SITE["categories"]
CAT_BY_ID = {c["id"]: c for c in CATS}
NEWEST = sorted(PLUGINS, key=lambda p: p["added"], reverse=True)
BUNDLES = json.loads((ROOT / "data/bundles.json").read_text())["bundles"]
BY_SLUG = {p["slug"]: p for p in PLUGINS}
BUNDLE_BY_SLUG = {b["slug"]: b for b in BUNDLES}


def e(s):
    return html.escape(str(s), quote=True)


class Page:
    """One output page: knows its own folder so links can be written relative to it."""

    def __init__(self, path):
        self.path = path.strip("/")            # "" for the home page, "plugins/halo" for a product

    def url(self, target, anchor=""):
        target = target.strip("/")
        depth = len(self.path.split("/")) if self.path else 0
        rel = "../" * depth + (target + "/" if target else "")
        if PREVIEW:
            rel += "index.html"
        if not rel:
            rel = "./"
        return rel + (("#" + anchor) if anchor else "")

    def asset(self, target):
        depth = len(self.path.split("/")) if self.path else 0
        return "../" * depth + target.strip("/")


def price(p):
    """'$10', or 'Coming soon' while the plug-in has no price yet (price: null)."""
    return f"${p['price']}" if p.get("price") is not None else "Coming soon"


def mailto(subject=""):
    return f"mailto:{SITE['email']}" + (f"?subject={e(subject)}" if subject else "")


# ---------------------------------------------------------------------------------------------- shared pieces
LOGO = ('<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="12.5" fill="none" '
        'stroke="#EFE6CF" stroke-width="2.5"/><circle cx="15" cy="15" r="4.5" fill="#F5994F"/></svg>')
CHEV_DOWN = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
CHEV_RIGHT = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def header(pg, current):
    def cur(name):
        return ' class="is-current" aria-current="page"' if current == name else ""
    portal = SITE.get("customer_portal") or pg.url("support", "purchases")
    flyout = "".join(
        f'<li><a href="{pg.url(c["path"])}">{e(c["name"])}<small>{e(c["hint"])}</small></a></li>' for c in CATS)
    flyout += f'<li><a href="{pg.url("plugins")}">All plug-ins<small>The whole catalog</small></a></li>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{pg.url("")}">{LOGO}<span>{e(SITE["name"])}</span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <ul>
        <li><a href="{pg.url("")}"{cur("home")}>Home</a></li>
        <li class="has-menu">
          <button class="nav-btn{' is-current' if current == 'products' else ''}" type="button" aria-expanded="false" aria-haspopup="true">Products {CHEV_DOWN}</button>
          <ul class="dropdown">
            <li class="has-sub">
              <button class="nav-btn" type="button" aria-expanded="false" aria-haspopup="true">Plug-ins {CHEV_RIGHT}</button>
              <ul class="flyout">{flyout}</ul>
            </li>
            <li><a href="{pg.url("bundles")}">Bundles <span class="tag">SAVE {max(bundle_saving(b)[1] for b in BUNDLES)}%</span></a></li>
            <li><a href="{pg.url("editors")}">Synth editors <span class="tag">SOON</span></a></li>
            <li><a class="all" href="{pg.url("plugins")}">Everything we make</a></li>
          </ul>
        </li>
        <li><a href="{pg.url("open-source")}"{cur("open-source")}>Open source</a></li>
        <li><a href="{pg.url("support")}"{cur("support")}>Support</a></li>
        <li><a href="{pg.url("about")}"{cur("about")}>About</a></li>
        <li><a class="purchases" href="{e(portal)}">Your purchases</a></li>
      </ul>
    </nav>
  </div>
</header>'''


def footer(pg):
    links = [("Terms", "legal/terms"), ("Privacy", "legal/privacy"), ("Refunds", "legal/refunds"),
             ("Licence", "legal/licence"), ("Open source", "open-source")]
    items = "".join(f'<a href="{pg.url(p)}">{n}</a>' for n, p in links)
    items += f'<a href="{mailto()}">{e(SITE["email"])}</a>'
    for s in SITE.get("socials", []):
        items += f'<a href="{e(s["url"])}">{e(s["name"])}</a>'
    return f'''<footer class="site-footer">
  <div class="wrap">
    <span>© {SITE["year"]} {e(SITE["company"])} · Checkout and tax by Polar</span>
    <nav aria-label="Footer">{items}</nav>
  </div>
</footer>'''


def layout(pg, title, description, current, body):
    full = f"{title} — {SITE['name']}" if title else f"{SITE['name']} — plug-ins for your DAW"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(description)}">
<meta name="theme-color" content="#1F3D2B">
<link rel="icon" href="{pg.asset("static/img/favicon.svg")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pg.asset("static/css/site.css")}">
</head>
<body>
{header(pg, current)}
<main id="main">
{body}
</main>
{footer(pg)}
<script src="{pg.asset("static/js/nav.js")}"></script>
</body>
</html>
'''


def shot(pg, p, label=None):
    if p.get("screenshot"):
        return f'<img src="{pg.asset("static/img/plugins/" + p["screenshot"])}" alt="{e(p["name"])} plug-in window" loading="lazy">'
    return f'<span class="placeholder">[{e(label or p["name"])} screenshot]</span>'


def card(pg, p):
    return f'''<a class="card" href="{pg.url("plugins/" + p["slug"])}">
  <div class="shot">{shot(pg, p)}</div>
  <div class="body">
    <span class="kind">{e(p["kind"])}</span>
    <span class="name">{e(p["name"])}</span>
    <span class="line">{e(p["card"])}</span>
    <span class="price">{price(p)}</span>
  </div>
</a>'''


def chips(pg, on):
    out = [f'<a class="chip{" on" if on == "all" else ""}" href="{pg.url("plugins")}">All</a>']
    for c in CATS:
        out.append(f'<a class="chip{" on" if on == c["id"] else ""}" href="{pg.url(c["path"])}">{e(c["name"])}</a>')
    return '<div class="filters">' + "".join(out) + "</div>"


def buy_href(p):
    return e(p["checkout"]) if p.get("checkout") else "#buy"


def buy_label(p, short=False):
    """'Buy — $10' once the plug-in has a checkout link; 'Coming soon' before launch."""
    if p.get("checkout"):
        return ("Buy now" if short else f"Buy — {price(p)}")
    if short or p.get("price") is None:
        return "Coming soon"
    return f"Coming soon — {price(p)}"


def write(path, text):
    f = OUT / path / "index.html" if path else OUT / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)


# ---------------------------------------------------------------------------------------------- pages
def home():
    pg = Page("")
    feat = ""
    for p in NEWEST[:2]:
        feat += f'''<article class="feature-card">
  <div class="shot">{shot(pg, p)}</div>
  <div class="body">
    <span class="eyebrow" style="margin:0">{e(p["kind"])}</span>
    <h2>{e(p["name"])}</h2>
    <p>{e(p["tagline"])}</p>
    <div class="btn-row" style="margin-top:12px">
      <a class="btn btn-cream" href="{pg.url("plugins/" + p["slug"])}">{buy_label(p)}</a>
      <a href="{pg.url("plugins/" + p["slug"])}">Read more</a>
    </div>
  </div>
</article>'''
    cards = "".join(card(pg, p) for p in NEWEST)
    credited = ", ".join(p["name"] for p in NEWEST if p["licence"] == "credited")
    gpl = " and ".join(p["name"] for p in NEWEST if p["licence"] == "gpl")
    own = ", ".join(p["name"] for p in NEWEST if p["licence"] == "own")
    body = f'''<section class="hero"><div class="wrap">
  <p class="eyebrow"><span class="new">New</span> · Just added</p>
  <h1>Odd little machines for your DAW.</h1>
  <div class="featured">{feat}</div>
</div></section>

<section class="cream band" id="catalog"><div class="wrap">
  <div class="section-head">
    <div><h2>All plug-ins</h2><p>From ${min(x["price"] for x in PLUGINS if x.get("price") is not None)} · drum machines ${max(x["price"] for x in PLUGINS if x["kind"] == "Drum machine")} · <a href="{pg.url("bundles")}">Save with bundles</a> · Mac and Windows</p></div>
    {chips(pg, "all")}
  </div>
  <div class="grid grid-fill">{cards}</div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <p class="eyebrow accent">Open source, credited</p>
    <h2 style="margin-bottom:16px">Built on great open-source work</h2>
    <p class="lead" style="font-size:17px">Several plug-ins grow out of open-source synth and module code. Each product page says what it is based on, who wrote the original, which licence covers which part, and why we may sell it.</p>
  </div>
  <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
    <div class="panel"><h3>Our own code</h3><p>{e(own)}.</p></div>
    <div class="panel"><h3>Built on credited code</h3><p>{e(credited)}. Our licence, plus the MIT notices of the code they use.</p></div>
    <div class="panel"><h3>GPL, source included</h3><p>{e(gpl)}. Full source code with every copy.</p></div>
    <a class="btn btn-line" style="justify-content:center;align-self:center" href="{pg.url("open-source")}">Licences and credits</a>
  </div>
</div></section>

<section class="band-tight" style="border-top:1px solid var(--green-line)"><div class="wrap grid">
  <div><h3>VST3, AU and CLAP</h3><p class="muted">Logic Pro, Ableton Live, Bitwig, Reaper, FL Studio and other hosts.</p></div>
  <div><h3>Mac and Windows</h3><p class="muted">Every release comes for both. Mac builds are universal (Apple Silicon and Intel), signed and notarized by Apple.</p></div>
  <div><h3>Try before you buy</h3><p class="muted">Every plug-in is a free download that runs in demo mode. Buy a licence key to unlock it; the key arrives by email right after checkout.</p></div>
  <div><h3>Taxes handled</h3><p class="muted">Checkout by Polar, which adds the right sales tax or VAT for your country.</p></div>
</div></section>'''
    write("", layout(pg, "", "Sequencers, drum machines, instruments and effects for your DAW, from alittlesound studios.", "home", body))


def bundle_saving(b):
    """(dollars saved, percent saved) against buying the bundle's plug-ins one by one."""
    separately = sum(BY_SLUG[s]["price"] for s in b["plugins"])
    return separately - b["price"], round(100 * (separately - b["price"]) / separately)


def in_bundles(pg, p):
    """'Also in the Drum machine bundle ($25 for 2)' under a plug-in's buy button."""
    links = [f'<a href="{pg.url("bundles")}#{b["slug"]}">{e(b["name"])}</a> (${b["price"]} for {len(b["plugins"])})'
             for b in BUNDLES if p["slug"] in b["plugins"]]
    return f'<p>Also in the {" and the ".join(links)}.</p>' if links else ""


def bundles():
    pg = Page("bundles")
    out = []
    for b in BUNDLES:
        saved, pct = bundle_saving(b)
        items = "".join(
            f'<li><a href="{pg.url("plugins/" + s)}"><span class="mini">{shot(pg, BY_SLUG[s])}</span>'
            f'<span><strong>{e(BY_SLUG[s]["name"])}</strong><small>{e(BY_SLUG[s]["kind"])} · ${BY_SLUG[s]["price"]}</small></span></a></li>'
            for s in b["plugins"])
        btn = (f'<a class="btn btn-orange" href="{e(b["checkout"])}">Buy — ${b["price"]}</a>' if b.get("checkout")
               else '<span class="btn btn-orange is-soon" aria-disabled="true">Coming soon</span>')
        out.append(f'''<article class="bundle" id="{e(b["slug"])}">
  <div class="bundle-head">
    <div>
      <h2>{e(b["name"])}</h2>
      <p>{e(b["blurb"])}</p>
    </div>
    <div class="bundle-buy">
      <p class="price">${b["price"]}</p>
      <p class="save">{len(b["plugins"])} plug-ins · ${saved + b["price"]} separately · save ${saved} ({pct}%)</p>
      {btn}
    </div>
  </div>
  <ul class="bundle-items">{items}</ul>
</article>''')
    body = f'''<section class="band"><div class="wrap">
  <p class="eyebrow">Bundles</p>
  <h1 style="margin-bottom:14px">Bundles</h1>
  <p class="lead">Get several plug-ins for less. You get a licence key for each plug-in in one email, and all of them in your purchases. For Mac and Windows.</p>
</div></section>
<section class="cream band"><div class="wrap bundle-list">{"".join(out)}</div></section>'''
    write("bundles", layout(pg, "Bundles", "Bundles of alittlesound studios plug-ins, for less than buying them one by one.", "products", body))


def catalog(cat=None):
    path = CAT_BY_ID[cat]["path"] if cat else "plugins"
    pg = Page(path)
    items = [p for p in NEWEST if cat is None or p["category"] == cat]
    title = CAT_BY_ID[cat]["name"] if cat else "All plug-ins"
    hint = CAT_BY_ID[cat]["hint"] if cat else "Everything we make, newest first"
    body = f'''<section class="band"><div class="wrap">
  <p class="eyebrow">Plug-ins</p>
  <h1 style="margin-bottom:14px">{e(title)}</h1>
  <p class="lead">{e(hint)}. For Mac and Windows.</p>
</div></section>
<section class="cream band"><div class="wrap">
  <div class="section-head"><p>{len(items)} plug-in{"s" if len(items) != 1 else ""}</p>{chips(pg, cat or "all")}</div>
  <div class="grid grid-fill">{"".join(card(pg, p) for p in items)}</div>
</div></section>'''
    write(path, layout(pg, title, f"{title} from alittlesound studios: {hint}.", "products", body))


# The "What is new" box on a product page. The plug-ins on open-source Eurorack code share one opening
# paragraph; the drum machines have their own (what_is_new in plugins.json); the Odd plug-ins have no box.
EURORACK_NEW = ("Our work was mainly to bring a Eurorack module into the DAW, with its own built-in modulation "
                "sources, so that it can be modulated as freely as its Eurorack counterpart. The foundation is the "
                "open-source code, and we looked for creative additions that make it as flexible as possible in a "
                "typical DAW setup.")


def what_is_new(pg, p):
    n = e(p["name"])
    eurorack = p["slug"] in BUNDLE_BY_SLUG["eurorack-style"]["plugins"]
    intro = EURORACK_NEW if eurorack else p.get("what_is_new")
    if not intro:
        return ""
    if p["licence"] == "credited":
        body = f'''<p>{e(intro)} We may sell it because that original code is released under the MIT licence, which lets anyone use, change and sell software built on it, as long as the original copyright and licence notices go with it.</p>
<p>Every download includes those notices in full, and they are listed on our Open source page.</p>'''
    elif p["licence"] == "gpl":
        src = SITE.get("source_repo") or pg.url("open-source", p["slug"])
        body = f'''<p>{e(intro)} We may sell it because the original code is released under the GNU GPL, which lets anyone charge for copies as long as every buyer also gets the complete source code under the same licence.</p>
<p>So {n} comes with its full source, and you are free to study it, change it and share it under the GPL. Your {price(p)} pays for the ready-to-use, signed plug-in and its support.</p>
<div class="btn-row" style="margin-bottom:14px"><a class="btn btn-cream" href="{e(src)}">Get the source code</a></div>'''
    else:
        body = f'''<p>{e(intro)}</p>
<p>{n} is entirely our own work, sold under the alittlesound studios licence: buy it once and use it on your own computers.</p>'''
    return f'''<div>
      <h2>What is new</h2>
      {body}
      <p>{e(p["not_affiliated"])}</p>
      <a class="btn btn-line" href="{pg.url("open-source", p["slug"])}">Full licence texts</a>
    </div>'''


def product(p):
    pg = Page("plugins/" + p["slug"])
    cat = CAT_BY_ID[p["category"]]
    different = "".join(f'<div class="panel"><p class="num">0{i + 1}</p><h3>{e(t)}</h3><p>{e(d)}</p></div>'
                        for i, (t, d) in enumerate(p["different"]))
    features = "".join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in p["features"])
    based = "".join(f"<p>{e(x)}</p>" for x in p["based_on"])
    credits = "".join(f'<li><strong>{e(w)}</strong>: {e(d)}. {e(c)}. <span class="lic">{e(l)}</span></li>'
                      for w, d, c, l in p["credits"])
    new_box = what_is_new(pg, p)
    # No "What is new" box (the Odd plug-ins): the not-affiliated line and licence link go under the credits.
    own_note = "" if new_box else (f'\n      <p class="muted" style="margin-top:14px">{e(p["not_affiliated"])} '
                                   f'<a href="{pg.url("open-source", p["slug"])}">Full licence texts</a></p>')
    is_new = p in NEWEST[:2]
    note = "Free demo download · Licence key by email · Tax handled by Polar" if p.get("checkout") else "Available soon · Free demo download · Licence key by email"
    manual_link = manual_nav = manual_help = ""
    if has_manual(p):
        murl = pg.url(manual_path(p))
        manual_link = f'\n      <a href="{murl}">Read the manual</a>'
        manual_nav = f'<a href="{murl}">Manual</a>'
        manual_help = f'<a href="{murl}">User manual</a> · '
    # Listen: a demo video (screen recording with its audio) when the plug-in has one; no section until then.
    listen = listen_nav = ""
    if p.get("demos"):
        vids = "".join(
            f'<figure class="demo-video"><video controls preload="none" playsinline '
            f'poster="{pg.asset("static/video/" + d["poster"])}"><source src="{pg.asset("static/video/" + d["file"])}" '
            f'type="video/mp4"></video><figcaption>{e(d["caption"])}</figcaption></figure>'
            for d in p["demos"])
        listen = f'''<section class="band-tight" id="listen"><div class="wrap">
  <h2 style="margin-bottom:22px">Listen</h2>
  {vids}
</div></section>

'''
        listen_nav = '<a href="#listen">Listen</a>'
    body = f'''<section class="product-hero"><div class="wrap split">
  <div>
    <p class="eyebrow">{'<span class="new">New</span> · ' if is_new else ''}<a href="{pg.url(cat["path"])}" style="text-decoration:none">{e(cat["name"])}</a> · {e(p["kind"])}</p>
    <h1>{e(p["name"])}</h1>
    <p class="lead">{e(p["tagline"])}</p>
    <div class="btn-row" style="margin-top:32px">
      <a class="btn btn-cream" href="{buy_href(p)}">{buy_label(p)}</a>
      <a href="#features">See what it does</a>{manual_link}
    </div>
    <p class="buy-note">Mac and Windows · {note}</p>
  </div>
  <div class="shot">{shot(pg, p, p["name"] + " screenshot or short video")}</div>
</div></section>

<nav class="page-nav" aria-label="On this page"><div class="wrap">
  <a href="#based">Based on</a><a href="#better">What’s different</a><a href="#features">Features</a>
  {listen_nav}<a href="#licence">Open source &amp; licence</a><a href="#buy">Requirements &amp; buy</a>{manual_nav}
</div></nav>

<section class="cream band" id="based"><div class="wrap split">
  <h2 class="split-label">What it’s based on</h2>
  <div class="split-body prose">{based}</div>
</div></section>

<section class="band" id="better"><div class="wrap">
  <h2 style="margin-bottom:28px">What’s different and better</h2>
  <div class="grid">{different}</div>
</div></section>

<section class="cream band" id="features"><div class="wrap">
  <h2 style="margin-bottom:28px">Features</h2>
  <div class="feature-list">{features}</div>
</div></section>

{listen}<section class="band-tight" id="licence"><div class="wrap">
  <div class="licence-box">
    <div>
      <p class="eyebrow accent">Open source &amp; licence</p>
      <h2>Who wrote what</h2>
      <ul class="credits">{credits}
        <li><strong>Plug-in framework and formats</strong>: iPlug2 (zlib), VST 3 SDK (MIT), CLAP (MIT), NanoVG (zlib).</li>
      </ul>{own_note}
    </div>
    {new_box}
  </div>
</div></section>

<section class="cream band" id="buy"><div class="wrap split">
  <div>
    <h2 style="margin-bottom:22px">Requirements</h2>
    <dl class="specs">
      <dt>Formats</dt><dd>{e(p["formats"])}</dd>
      <dt>Mac</dt><dd>macOS 11 or later, Apple Silicon and Intel, signed and notarized</dd>
      <dt>Windows</dt><dd>Windows 10 or 11, 64-bit (VST3 and CLAP)</dd>
      <dt>Tested in</dt><dd>Logic Pro, Ableton Live</dd>
      <dt>Help</dt><dd>{manual_help}<a href="{pg.url("support")}">Install guide and FAQ</a></dd>
    </dl>
  </div>
  <div class="buy-box" style="flex:1 1 320px">
    <p style="margin:0">{e(p["name"])}</p>
    <p class="price{" price-soon" if p.get("price") is None else ""}">{price(p)}</p>
    <a class="btn btn-orange" href="{buy_href(p)}">{buy_label(p, short=True)}</a>
    {in_bundles(pg, p)}
    <p>Your licence key arrives by email right after checkout. Sales tax or VAT is added at checkout.</p>
    {downloads(p)}
  </div>
</div></section>'''
    write(pg.path, layout(pg, p["name"], f'{p["name"]}: {p["tagline"]}', "products", body))


def downloads(p):
    """The free demo download for a plug-in page: Mac and Windows buttons, or a note until the zips are public."""
    d = p.get("downloads") or {}
    if p.get("demo") == "midi":
        limit = "pauses its notes for about 2 seconds every 30 seconds"
    else:
        limit = "goes silent for about 2 seconds every 30 seconds"
    if p.get("demo_drag_locked") and p.get("demo_export_locked"):
        limit += ", and Drag MIDI and Export MIDI are locked"
    elif p.get("demo_drag_locked"):
        limit += ", and Drag MIDI is locked"
    src = (f' Its source code is <a href="{e(SITE["source_repo"])}">on GitHub</a>.'
           if p["licence"] == "gpl" and SITE.get("source_repo") else "")
    links = "".join(f'<a class="btn btn-line" href="{e(d[k])}">Download for {n} <small>{d.get(k + "_mb", "")} MB</small></a>'
                    for k, n in (("mac", "Mac"), ("windows", "Windows")) if d.get(k))
    if links and d.get("version"):
        links += f'<p class="dl-version">Version {e(d["version"])} · free demo</p>'
    head = (f'<div class="dl-buttons">{links}</div>' if links
            else '<p class="dl-soon"><strong>Free demo download coming soon.</strong></p>')
    return f'''<div class="demo-dl">
      {head}
      <p>Free to try: until you enter a licence key, {e(p["name"])} {limit}. Everything else works.{src}</p>
    </div>'''

# ---------------------------------------------------------------------------------------------- manuals
# Each plug-in's user manual is manuals/<slug>.md (the same text as the PDF in static/manuals/), shown at
# /plugins/<slug>/manual/. The plug-ins link to these addresses, so keep them.
MANUALS = ROOT / "manuals"


def manual_path(p):
    return f"plugins/{p['slug']}/manual"


def has_manual(p):
    return (MANUALS / f"{p['slug']}.md").exists()


def manual_pdf(p):
    """static/manuals/<Name>-manual.pdf for this plug-in, if there is one (Oddstep One's is OddstepOne-manual.pdf)."""
    key = p["slug"].replace("-", "")
    for f in sorted((ROOT / "static/manuals").glob("*-manual.pdf")):
        if f.name[:-len("-manual.pdf")].lower() == key:
            return f"static/manuals/{f.name}"
    return None


def slugify(text, sep="-"):
    """Heading ids, the same as the PDFs' (so links such as #kits work in both)."""
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text).strip("-")


def manual(p):
    import markdown                     # only the manual pages need it: pip install -r requirements.txt
    pg = Page(manual_path(p))
    src = (MANUALS / f"{p['slug']}.md").read_text(encoding="utf-8")
    # The first lines are the PDF's cover: "# Name 1.2.1" and "*User manual · ...*". The page header shows them.
    title_m = re.search(r"^# (.+)$", src, re.M)
    version = re.search(r"(\d+\.\d+\.\d+)\s*$", title_m.group(1)) if title_m else None
    src = src.replace(title_m.group(0), "", 1) if title_m else src
    sub_m = re.search(r"^\*User manual[^*\n]*\*\s*$", src, re.M)
    src = src.replace(sub_m.group(0), "", 1) if sub_m else src
    # Pictures: images/<Name>.png in the manuals folder → the site's copy, static/img/manuals/<slug>.png.
    src = re.sub(r"\]\(images/[^)]+\)", "](" + pg.asset(f"static/img/manuals/{p['slug']}.png") + ")", src)
    content = markdown.markdown(src, extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc"],
                                extension_configs={"toc": {"slugify": slugify}})
    content = content.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    content = re.sub(r'<p><img ([^>]*)></p>', r'<figure class="manual-shot"><img \1></figure>', content, count=1)
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', content)
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
    pdf = manual_pdf(p)
    pdf_btn = (f'<a class="btn btn-cream" href="{pg.asset(pdf)}" download>Download the PDF</a>' if pdf else "")
    ver = f" · Version {version.group(1)}" if version else ""
    body = f'''<section class="band-tight manual-head"><div class="wrap">
  <p class="eyebrow"><a href="{pg.url("plugins/" + p["slug"])}" style="text-decoration:none">{e(p["name"])}</a> · User manual{e(ver)}</p>
  <h1>{e(p["name"])} manual</h1>
  <p class="lead">{e(p["tagline"])}</p>
  <div class="btn-row" style="margin-top:28px">
    {pdf_btn}
    <a class="btn btn-line" href="{pg.url("plugins/" + p["slug"])}">About {e(p["name"])}</a>
    <a href="{pg.url("support")}">Install help and support</a>
  </div>
</div></section>
<section class="manual-body"><div class="wrap manual">
  <nav class="manual-toc" aria-label="Contents"><p class="eyebrow">Contents</p><ol>{toc}</ol></nav>
  <article class="doc manual-text">{content}</article>
</div></section>'''
    write(pg.path, layout(pg, f'{p["name"]} manual', f'The {p["name"]} user manual: installing, the controls, using it in your DAW, and troubleshooting.', "products", body))


def editors():
    pg = Page("editors")
    body = f'''<section class="band"><div class="wrap doc">
  <p class="eyebrow"><span class="accent">Coming soon</span> · Products</p>
  <h1 style="margin-bottom:20px">Synth editors</h1>
  <p class="lead">Plug-ins that read the sound from your hardware synth, save it with your project, and send it back to the synth when you reopen the song. No more lost patches between sessions.</p>
  <div class="btn-row" style="margin-top:32px"><a class="btn btn-cream" href="{mailto("Tell me when the synth editors are out")}">Tell me when they’re out</a></div>
</div></section>'''
    write("editors", layout(pg, "Synth editors", "Editor plug-ins for hardware synths, coming soon from alittlesound studios.", "products", body))


def open_source():
    pg = Page("open-source")
    rows = ""
    for p in NEWEST:
        lic = {"own": "Our own code", "credited": "Our licence + credited MIT code", "gpl": "GPL, source included"}[p["licence"]]
        cred = "".join(f'<li><strong>{e(w)}</strong>: {e(c)}. <span class="lic">{e(l)}</span></li>' for w, d, c, l in p["credits"])
        src = ""
        if p["licence"] == "gpl":
            src = (f'<p><a href="{e(SITE["source_repo"])}">Source code</a></p>' if SITE.get("source_repo")
                   else '<p class="muted">The complete source code comes with every download and will be published here at launch.</p>')
        rows += f'''<div class="panel" id="{p["slug"]}">
  <p class="num">{e(lic)}</p>
  <h3><a href="{pg.url("plugins/" + p["slug"])}">{e(p["name"])}</a></h3>
  <ul class="credits" style="margin-top:10px">{cred}</ul>{src}
</div>'''
    body = f'''<section class="band"><div class="wrap doc">
  <p class="eyebrow accent">Open source</p>
  <h1 style="margin-bottom:20px">Credits and licences</h1>
  <p class="lead">Several of our plug-ins build on open-source code by other people. Here is who wrote what, which licence covers it, and what that means for you.</p>
  <h2>Three kinds of plug-in</h2>
  <ul>
    <li><strong>Our own code.</strong> Written from scratch and sold under the alittlesound studios licence.</li>
    <li><strong>Our licence plus credited MIT code.</strong> The MIT licence lets anyone use, change and sell software built on the code, as long as the original copyright and licence notices go with it. We include them in every download.</li>
    <li><strong>GPL.</strong> The GPL lets anyone charge for copies, as long as every buyer also gets the complete source code under the same licence. You are free to study, change and share these plug-ins under the GPL.</li>
  </ul>
</div></section>
<section class="band-tight" style="padding-top:0"><div class="wrap grid">{rows}</div></section>
<section class="band"><div class="wrap doc">
  <h2>In every plug-in</h2>
  <ul>
    <li>iPlug2, the plug-in framework: zlib-style licence</li>
    <li>Steinberg VST 3 SDK: MIT licence</li>
    <li>CLAP: MIT licence</li>
    <li>NanoVG, the drawing library: zlib licence</li>
    <li>Fonts: SIL Open Font License 1.1 or Apache 2.0</li>
  </ul>
  <p>The full text of every licence is in each download’s <code>licenses</code> folder.</p>
  <p class="muted">VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc. Other names belong to their owners and are used only to say truthfully what inspired a plug-in or where its code comes from.</p>
</div></section>'''
    write("open-source", layout(pg, "Open source", "Credits and licences for alittlesound studios plug-ins.", "open-source", body))


def support():
    pg = Page("support")
    manuals = "".join(f'<li><a href="{pg.url(manual_path(p))}">{e(p["name"])}</a> <span class="muted">{e(p["kind"])}</span></li>'
                      for p in sorted(PLUGINS, key=lambda p: p["name"].lower()) if has_manual(p))
    body = f'''<section class="band"><div class="wrap doc">
  <p class="eyebrow">Support</p>
  <h1 style="margin-bottom:20px">Install guides and help</h1>
  <p class="lead">Stuck? Most answers are below. If not, email <a href="{mailto("Support")}">{e(SITE["email"])}</a> and we’ll help.</p>

  <h2>Installing on a Mac</h2>
  <p>Mac downloads are signed and notarized by Apple, so they open without security warnings.</p>
  <ol>
    <li>Open the download (a .zip) to get the plug-in files.</li>
    <li>Copy each file into its folder. In Finder choose <strong>Go → Go to Folder…</strong> and paste the path:
      <ul>
        <li><code>.component</code> (Audio Unit, for Logic and GarageBand): <code>/Library/Audio/Plug-Ins/Components</code></li>
        <li><code>.vst3</code> (for Ableton Live, Bitwig, Reaper and others): <code>/Library/Audio/Plug-Ins/VST3</code></li>
        <li><code>.clap</code> (for Bitwig, Reaper and other CLAP hosts): <code>/Library/Audio/Plug-Ins/CLAP</code></li>
      </ul>
    </li>
    <li>Restart your DAW, or ask it to rescan plug-ins.</li>
  </ol>
  <div class="notice"><p>MIDI plug-ins (Oddstep, Oddstep One, OddArp, Meloddity, Terrain) appear in Logic under <strong>MIDI FX</strong>, not Instruments. In Ableton Live, load the VST3 on a MIDI track before your instrument.</p></div>

  <h2>Installing on Windows</h2>
  <ol>
    <li>Unzip the download.</li>
    <li>Copy the <code>.vst3</code> file to <code>C:\\Program Files\\Common Files\\VST3</code> and the <code>.clap</code> file to <code>C:\\Program Files\\Common Files\\CLAP</code>.</li>
    <li>Restart your DAW, or ask it to rescan plug-ins.</li>
  </ol>
  <p>Every purchase includes both the Mac and Windows versions.</p>

  <h2 id="purchases">Your purchases</h2>
  <p>Your licence key arrives by email right after checkout. Lost it? Use the <strong>Your purchases</strong> link at the top of every page and sign in with the email you bought with to see your keys. One key works on 3 computers; you can deactivate a computer there yourself to move the key to a new one.</p>

  <h2 id="demo">Demo mode</h2>
  <p>Every plug-in is a free download from its page here. Until you enter a licence key it runs in demo mode: everything works, including saving with your project, but audio plug-ins fade to silence for about 2 seconds every 30 seconds, and MIDI plug-ins pause the notes they make for the same 2 seconds (MIDI you play on the track still passes through). Drag MIDI is part of the full version: on CrunchBaby, FMDrum81, OddArp, Oddstep, Oddstep One and Meloddity it unlocks with your key, and so does Export MIDI on CrunchBaby and FMDrum81. Enter your key in the plug-in to unlock it; there is nothing new to download. After it is activated once on a computer, the licence works offline.</p>

  <h2 id="manuals">User manuals</h2>
  <p>Every plug-in has a full manual: installing, every control, using it in your DAW, and what to do if something goes wrong. Read it here or download the PDF.</p>
  <ul class="manual-list">{manuals}</ul>

  <h2>Questions</h2>
  <div class="faq">
    <details><summary>Which DAWs does it work in?</summary><p>Any host that loads VST3, Audio Unit (Mac) or CLAP plug-ins. We test every release in Logic Pro and Ableton Live.</p></details>
    <details><summary>Does it run natively on Apple Silicon?</summary><p>Yes. Every Mac plug-in is a universal build for Apple Silicon and Intel, macOS 11 or later, signed and notarized by Apple.</p></details>
    <details><summary>Do I get both Mac and Windows?</summary><p>Yes. One purchase covers both, and every release comes out for both at the same time.</p></details>
    <details><summary>Do updates cost anything?</summary><p>No. Updates are free: download the latest version from the plug-in’s page, and your licence key keeps working.</p></details>
    <details><summary>Can I get a refund?</summary><p>See our <a href="{pg.url("legal/refunds")}">refund policy</a>, or email us.</p></details>
    <details><summary>Why do some plug-ins come with source code?</summary><p>They are based on GPL code, which means every buyer also gets the source. See <a href="{pg.url("open-source")}">Open source</a>.</p></details>
  </div>
</div></section>'''
    write("support", layout(pg, "Support", "Install guides, answers and help for alittlesound studios plug-ins.", "support", body))


def about():
    pg = Page("about")
    story = "".join(f"<p>{e(x)}</p>" for x in SITE["story"])
    body = f'''<section class="band"><div class="wrap">
  <p class="eyebrow accent">About</p>
  <h1 style="margin-bottom:26px;max-width:900px">A small plug-in maker in New York.</h1>
  <p class="lead">alittlesound studios builds sequencers, drum machines, instruments and effects for your DAW, and soon editors for hardware synths. Each one starts from an instrument or idea we love and adds what a computer does best.</p>
</div></section>
<section class="cream band"><div class="wrap split">
  <h2 class="split-label">Our story</h2>
  <div class="split-body prose">{story}</div>
</div></section>
<section class="band"><div class="wrap">
  <h2 style="margin-bottom:28px">How we work</h2>
  <div class="grid">
    <div class="panel"><p class="num">01</p><h3>Hardware ideas, made for the DAW</h3><p>Each plug-in keeps what makes its inspiration special, then adds LFOs you can see, dice to roll new ideas, and patterns you can drag straight into a song.</p></div>
    <div class="panel"><p class="num">02</p><h3>Open source, credited in full</h3><p>Where a plug-in builds on someone else’s open-source code, its page names them and the licence. GPL plug-ins come with their full source code.</p></div>
    <div class="panel"><p class="num">03</p><h3>Tested before it ships</h3><p>Every release is tested in Logic Pro and Ableton Live, and checked with Apple’s and the industry’s plug-in validators.</p></div>
  </div>
</div></section>
<section class="band-tight" style="padding-top:0"><div class="wrap grid">
  <div><p class="eyebrow">Company</p><p>{e(SITE["company"])}<br>{e(SITE["location"])}</p></div>
  <div><p class="eyebrow">Contact</p><p><a href="{mailto()}">{e(SITE["email"])}</a></p></div>
  <div><p class="eyebrow">Help</p><p><a href="{pg.url("support")}">Support and install guides</a></p></div>
</div></section>'''
    write("about", layout(pg, "About", "About alittlesound studios, a small plug-in maker in New York.", "about", body))


def legal(path, title):
    pg = Page(path)
    body = f'''<section class="band"><div class="wrap doc">
  <p class="eyebrow">Legal</p>
  <h1 style="margin-bottom:20px">{e(title)}</h1>
  <div class="notice"><p>This page is being written and will be here before launch. Questions in the meantime: <a href="{mailto(title)}">{e(SITE["email"])}</a>.</p></div>
</div></section>'''
    write(path, layout(pg, title, f"{title} for alittlesound studios.", "", body))


def not_found():
    pg = Page("")
    body = f'''<section class="band"><div class="wrap doc">
  <p class="eyebrow accent">404</p>
  <h1 style="margin-bottom:20px">That page wandered off.</h1>
  <p class="lead">Try the <a href="/">home page</a> or <a href="/plugins/">all plug-ins</a>.</p>
</div></section>'''
    (OUT / "404.html").write_text(layout(pg, "Page not found", "Page not found.", "", body))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT / "static")
    if (ROOT / "CNAME").exists():
        shutil.copy(ROOT / "CNAME", OUT / "CNAME")
    home()
    catalog()
    bundles()
    for c in CATS:
        catalog(c["id"])
    for p in PLUGINS:
        product(p)
        if has_manual(p):
            manual(p)
    editors()
    open_source()
    support()
    about()
    for path, title in [("legal/terms", "Terms of sale"), ("legal/privacy", "Privacy policy"),
                        ("legal/refunds", "Refund policy"), ("legal/licence", "Licence agreement")]:
        legal(path, title)
    not_found()
    print(f"built {sum(1 for _ in OUT.rglob('*.html'))} pages into {OUT}{' (preview links)' if PREVIEW else ''}")


if __name__ == "__main__":
    main()
