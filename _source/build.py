"""Build index.html from content.py.

python3 build.py preview  -> images inlined as data URIs (for the private Claude preview)
python3 build.py site OUT -> images as files (for GitHub Pages)
"""
import base64, html, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import content as C

ASSETS = pathlib.Path("/home/claude/site-assets")
COVERS = ASSETS / "covers"
e = html.escape
MODE = "preview"

ICONS = {
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="17.4" cy="6.6" r="1.4" fill="currentColor"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.2 3h3c.3 2.2 1.7 3.6 3.8 3.9v3c-1.5 0-2.8-.4-3.9-1.1v6.3a5.6 5.6 0 1 1-5.6-5.6c.3 0 .6 0 .9.1v3.1a2.6 2.6 0 1 0 1.8 2.4V3z" fill="currentColor"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3.5" fill="currentColor"/><rect x="6.3" y="10" width="2.6" height="7.6" fill="var(--icon-cut)"/><circle cx="7.6" cy="7.2" r="1.6" fill="var(--icon-cut)"/><path d="M10.9 10h2.5v1.1c.5-.8 1.4-1.3 2.6-1.3 2 0 3 1.2 3 3.5v4.3h-2.6v-3.9c0-1.1-.4-1.7-1.3-1.7s-1.6.6-1.6 1.8v3.8h-2.6z" fill="var(--icon-cut)"/></svg>',
    "pinterest": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="currentColor"/><path d="M12.4 5.6c-3.7 0-5.6 2.6-5.6 4.8 0 1.3.5 2.5 1.6 2.9.2.1.3 0 .4-.2l.2-.6c0-.2 0-.3-.1-.4-.3-.4-.5-.9-.5-1.5 0-2 1.5-3.7 3.8-3.7 2.1 0 3.2 1.3 3.2 3 0 2.2-1 4.1-2.5 4.1-.8 0-1.4-.7-1.2-1.5.2-1 .7-2 .7-2.7 0-.6-.3-1.1-1-1.1-.8 0-1.4.8-1.4 1.9 0 .7.2 1.2.2 1.2l-1 4.1c-.2.9-.1 2.1 0 2.8h.6c.4-.6 1.1-1.9 1.3-2.7l.5-1.9c.3.5 1 .9 1.8.9 2.4 0 4-2.2 4-5.1 0-2.2-1.9-4.3-4.9-4.3z" fill="var(--icon-cut)"/></svg>',
}
HEADPHONES = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 14v-2a8 8 0 0 1 16 0v2" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><rect x="3" y="13" width="5" height="7" rx="2" fill="currentColor"/><rect x="16" y="13" width="5" height="7" rx="2" fill="currentColor"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h12m-5-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.8"/><path d="m15.5 15.5 5 5" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg>'


def img_src(key):
    if MODE == "preview":
        return "data:image/webp;base64," + base64.b64encode((COVERS / f"{key}.webp").read_bytes()).decode()
    return f"covers/{key}.webp"


def a(href, inner, cls):
    if href.startswith("/"):
        return f'<a class="{cls}" href="{e(href)}">{inner}</a>'
    return f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener">{inner}</a>'


def peek(url, label="Peek inside my classroom"):
    return a(url, f'<span class="peek-play">{PLAY}</span><span>{e(label)}</span>', "peek")


def cover(p):
    if p.get("img"):
        return f'<div class="cover"><img src="{img_src(p["img"])}" alt="" loading="lazy"></div>'
    return f'<div class="cover cover-text"><span>{e(p.get("cv", p["t"]))}</span></div>'


FOLDER = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4.6l2 2.2h8.4A1.5 1.5 0 0 1 21 8.7v9.8a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z" fill="currentColor"/></svg>'


def drive_window(title, folders, cls=""):
    rows = "".join(f'<li>{FOLDER}<span>{e(f)}</span></li>' for f in folders)
    return f'''<div class="drive {cls}" role="img" aria-label="Folders inside the {e(title)}">
  <div class="drive-bar"><span></span><span></span><span></span><b>{e(title)}</b></div>
  <ul>{rows}</ul>
</div>'''


def card(p, tone):
    tags = []
    if p.get("best"):
        tags.append('<span class="tag tag-best">Best seller</span>')
    if p.get("free") or p["s"] == "free":
        tags.append('<span class="tag tag-free">Free</span>')
    if p.get("tpt"):
        tags.append('<span class="tag">On TPT</span>')
    if p.get("audio"):
        tags.append('<span class="tag tag-free">Free audio</span>')
    cta = "Get it free" if (p.get("free") or p["s"] == "free") else "Shop now"
    reel = (peek(p["r"], p["rl"]) if p.get("rl") else peek(p["r"])) if p.get("r") else ""
    if p.get("audio"):
        reel += a(p["audio"], f'<span class="peek-play">{HEADPHONES}</span><span>Listen free: the audio I play in class</span>', "peek")
        reel += f'<span class="audio-credit">{e(p.get("audio_credit", ""))}</span>' 
    if p.get("alt"):
        reel += a(p["alt"][0], f'<span class="peek-play">{ARROW}</span><span>{e(p["alt"][1])}</span>', "peek")
    inside = ""
    if p.get("tour") or p.get("doc"):
        bits = []
        if p.get("doc"):
            bits.append(a(p["doc"], "See everything that's in the Drive", "inside-link"))
        if p.get("tour"):
            bits.append(a(p["tour"], f'<span class="peek-play">{PLAY}</span><span>Watch a video tour of the Drive</span>', "peek"))
        inside = f'<div class="inside-row card-inside">{"".join(bits)}</div>'
    if p.get("inside"):
        folders = getattr(C, p["inside"])
        inside = f'<details class="inside"><summary>See what\'s inside the Drive</summary>{drive_window(p["t"], folders, "drive-small")}</details>'
        p = dict(p, kw=p.get("kw", "") + " " + " ".join(folders))
    search = " ".join([p["t"], p["d"], p.get("kw", ""), "free" if (p.get("free") or p["s"] == "free") else ""]).lower()
    return f'''<article class="card card-{tone}" data-search="{e(search)}">
  {cover(p)}
  <div class="card-body">
    <div class="card-tags">{"".join(tags)}</div>
    <h4>{e(p["t"])}</h4>
    <p>{e(p["d"])}</p>
    <div class="card-actions">{a(p["u"], e(cta) + ARROW, "btn btn-small")}{reel}</div>
    {inside}
  </div>
</article>'''


def socials(cls):
    return "".join(a(url, f'{ICONS[key]}<span>{e(name)}</span>', f"social {cls}") for key, name, url in C.SOCIALS)


def head(title, sub, hid, extra="", eyebrow=""):
    eb = f'<p class="eyebrow">{e(eyebrow)}</p>' if eyebrow else ""
    return f'<div class="block-head">{eb}<h2 id="{hid}" class="section-title">{e(title)}</h2><p class="block-sub">{e(sub)}</p>{extra}</div>'


def build():
    logo_bytes = (ASSETS / "logo-560.webp").read_bytes()
    if MODE == "preview":
        logo_src = "data:image/webp;base64," + base64.b64encode(logo_bytes).decode()
        fav = '<link rel="icon" href="data:image/png;base64,' + base64.b64encode((ASSETS / "favicon.png").read_bytes()).decode() + '">'
    else:
        logo_src = "logo.webp"
        fav = '<link rel="icon" href="favicon.png">'

    by = lambda s: [p for p in C.PRODUCTS if p["s"] == s]
    tones = {"ela": "pink", "history": "blue", "projects": "violet", "setup": "sun"}

    quick = "".join(
        a(url, f'<span class="q-title">{e(t)}</span><span class="q-sub">{e(sub)}</span><span class="q-arrow">{ARROW}</span>', "quick")
        for t, sub, url in C.QUICK_LINKS
    )

    bs = C.BEST_SELLER
    bs_stats = "".join(f"<li>{e(s)}</li>" for s in bs["stats"])
    inside_bits = []
    if bs.get("inside_doc"):
        inside_bits.append(a(bs["inside_doc"], "See everything that's in the Drive", "inside-link"))
    if bs.get("tour_video"):
        inside_bits.append(a(bs["tour_video"], f'<span class="peek-play">{PLAY}</span><span>Watch a video tour of the Drive</span>', "peek"))
    inside_link = f'<div class="inside-row">{"".join(inside_bits)}</div>' if inside_bits else ""

    sp = C.SPOTLIGHT
    sp_buttons = "".join(a(u, e(t) + ARROW, "btn btn-glow" if i == 0 else "btn btn-ghost") for i, (t, u) in enumerate(sp["buttons"]))
    spooky_cards = "".join(card(p, "night") for p in by("spooky"))

    def one_reel(url, title):
        if MODE == "preview":
            return f'''<a class="reel" href="{e(url)}" target="_blank" rel="noopener">
          <span class="reel-play">{PLAY}</span>
          <span class="reel-title">{e(title)}</span>
          <span class="reel-sub">Watch on Instagram</span>
        </a>'''
        return f'''<div class="reel reel-embed">
          <blockquote class="instagram-media" data-instgrm-permalink="{e(url)}?utm_source=ig_embed" data-instgrm-version="14">
            <a href="{e(url)}" target="_blank" rel="noopener" class="reel-fallback"><span class="reel-play">{PLAY}</span><span class="reel-title">{e(title)}</span><span class="reel-sub">Watch on Instagram</span></a>
          </blockquote>
        </div>'''
    reels = sp.get("reels") or [(sp["reel"], sp["reel_title"])]
    reel_block = "".join(f'<div class="spot-reel">{one_reel(u, t)}</div>' for u, t in reels)

    def site_img(path):
        if MODE == "preview":
            return "data:image/jpeg;base64," + base64.b64encode((pathlib.Path(__file__).parent.parent / path).read_bytes()).decode()
        return path
    cf = C.CLAUDE_FEATURE
    cf_stats = "".join(f"<li>{e(x)}</li>" for x in cf["stats"])
    tk = C.TOOLKIT
    tk_list = "".join(f"<li>{e(x)}</li>" for x in C.BTS_INSIDE if x != "1. Start Here")
    pop_block = "".join(f'<div class="spot-reel">{one_reel(u, t)}</div>' for u, t in C.POPULAR_REELS)

    csh = C.CLAUDE_SHOP
    def claude_card(p):
        bl = "".join(f"<li>{e(x)}</li>" for x in p["bullets"])
        extra = ""
        if p.get("reel"):
            extra += peek(p["reel"][0], p["reel"][1])
        if p.get("extra"):
            extra += a(p["extra"][0], f'<span>{e(p["extra"][1])}</span>{ARROW}', "free-link")
        search = " ".join([p["t"], p["d"], p["hook"], p.get("kw", "")]).lower()
        return f'''<article class="card claude-card" data-search="{e(search)}">
  {a(p["u"], f'<img src="{img_src(p["img"])}" alt="{e(p["t"])}" loading="lazy">', "claude-img")}
  <div class="card-body">
    <h4>{e(p["t"])}</h4>
    <p class="claude-price">{e(p["price"])}</p>
    <p class="claude-hook">{e(p["hook"])}</p>
    <p>{e(p["d"])}</p>
    <ul class="claude-list">{bl}</ul>
    <p class="claude-note">{e(p["note"])}</p>
    {a(p["u"], "Get it" + ARROW, "btn")}
    <p class="claude-addon">{e(p["addon"])}</p>
    {extra}
  </div>
</article>'''
    claude_cards = "".join(claude_card(p) for p in C.CLAUDE_PRODUCTS)
    claude_vids = "".join(a(u, f'<span class="peek-play">{PLAY}</span><span class="cv-t">{e(t)}</span><span class="cv-s">See it here &middot; {e(v)}</span>', "cvid") for u, t, v in C.CLAUDE_REELS)
    addon_list = "".join(f"<li>{e(x)}</li>" for x in csh["addon"])
    cs = C.CLAUDE_SITE
    claude_cta = f'''<div class="cta-box cta-claude">
      <div class="cta-copy"><p class="eyebrow">{e(cs["eyebrow"])}</p><h3 class="cta-title">{e(cs["headline"])}</h3><p>{e(cs["body"])}</p>
      {a(cs["url"], "Open my Free Claude Guide" + ARROW, "btn")}</div>
    </div>'''
    bts_cta = f'''<div class="cta-box">
      <a class="cta-cover" href="{e(C.TC + "back-to-school-growing-drive/")}" target="_blank" rel="noopener"><img src="{img_src("bts")}" alt="{e(C.TOOLKIT_NAME)}" loading="lazy"></a>
      <div class="cta-copy"><p><strong>Want ALL my guides in one place?</strong> Grab my {e(C.TOOLKIT_NAME)}. It's packed with my AI tools and guides, plus everything you need to set up a smooth school year where YOU are in charge of your plans (not the other way around).</p>
      {a(C.TC + "back-to-school-growing-drive/", "Get the Toolkit Drive" + ARROW, "btn")}</div>
    </div>'''

    gallery = "".join(f'<figure class="poe-frame"><img src="{img_src(k)}" alt="{e(alt)}" loading="lazy"></figure>' for k, alt in sp.get("gallery", []))
    gallery += '<p class="poe-credit">Portrait and illustrations: Edgar Allan Poe daguerreotype (1848), Gustave Dore\'s The Raven (1884), Harry Clarke (1919). Public domain.</p>'
    BAT = '<svg viewBox="0 0 64 30" aria-hidden="true"><path d="M32 9c-1.6-3.4-3.6-4.6-5.6-4.6.9 1.7.9 3 .1 4.1C23.6 5.6 17.6 4.7 12.4 6.8c3.9 1.8 6.2 4.6 6.3 8.4-3.1-1.9-7-2-10.4-.2 5.8 1.1 9.8 4.2 11.9 9 2.3-3.7 5.9-5.6 9.2-5.6L32 22l2.6-3.6c3.3 0 6.9 1.9 9.2 5.6 2.1-4.8 6.1-7.9 11.9-9-3.4-1.8-7.3-1.7-10.4.2.1-3.8 2.4-6.6 6.3-8.4-5.2-2.1-11.2-1.2-14.1 1.7-.8-1.1-.8-2.4.1-4.1-2 0-4 1.2-5.6 4.6z" fill="currentColor"/></svg>'
    bats = "".join(f'<span class="bat bat-{i}">{BAT}</span>' for i in range(1, 6))

    NAV = [
        ("best-seller", "PBL Drive", []),
        ("toolkit", "Toolkit Drive", []),
        ("claude", "Claude", []),
        ("popular", "Favorite Videos", []),
        ("shop", "Shop the Classroom", [(k, n) for k, n in C.SHOP_GROUPS]),
        ("teacher", "Teacher Guides", []),
        ("free", "Free Resources", []),
        ("spotlight", "The Poe Corner", []),
        ("reviews", "Reviews", []),
        ("find-me", "Find Me Everywhere", []),
        ("about", "About", []),
        ("/free-claude-guide/", "Free Claude Guide", []),
    ]
    href = lambda i: i if i.startswith("/") else "#" + i
    nav_inline = "".join(f'<a href="{href(i)}">{e(n)}</a>' for i, n, _ in NAV if i in ("best-seller", "toolkit", "claude", "shop", "free"))
    nav_menu = "".join(
        f'<a class="menu-main" href="{href(i)}">{e(n)}</a>' + "".join(f'<a class="menu-sub" href="#{si}">{e(sn)}</a>' for si, sn in subs)
        for i, n, subs in NAV)

    def rev_url(u):
        if u.startswith("@"):
            return next(p["u"] for p in C.PRODUCTS if p["t"] == u[1:])
        return u
    reviews = "".join(
        f'<figure class="review"><div class="stars" aria-label="5 out of 5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div>'
        f'<blockquote>{e(q)}</blockquote><figcaption><b>{e(n)}</b><span>'
        + (a(rev_url(u), e(prod), "review-prod") if u else f'<span class="review-prod">{e(prod)}</span>')
        + '</span></figcaption></figure>'
        for q, n, prod, u in C.REVIEWS)
    ff = C.FAN_FAVORITE
    shop_nav = "".join(f'<a class="chip chip-{tones[k]}" href="#{k}">{e(n)}</a>' for k, n in C.SHOP_GROUPS)
    shop = "".join(
        f'<div class="group" id="{k}"><h3 class="group-title"><span class="dot dot-{tones[k]}"></span>{e(n)}</h3>'
        f'<div class="grid">{"".join(card(p, tones[k]) for p in by(k))}</div></div>'
        for k, n in C.SHOP_GROUPS
    )
    teacher = "".join(card(p, "violet") for p in by("teacher"))
    free = "".join(card(p, "free") for p in by("free"))
    about = "".join(f"<p>{e(t)}</p>" for t in C.ABOUT)
    css = (pathlib.Path(__file__).parent / "style.css").read_text()
    js = (pathlib.Path(__file__).parent / "search.js").read_text()

    return f'''<title>Michaela Arabia: The Balanced Teach</title>
<meta name="description" content="Middle school ELA and history units, PBL, AI tools for teachers, and freebies from Michaela Arabia, The Balanced Teach.">
{fav}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@600;700;800;900&family=Quicksand:wght@700&display=swap">
<style>
{css}
</style>

<nav class="topnav" aria-label="Site sections">
  <div class="wrap topnav-inner">
    <a class="topnav-name" href="#top">Michaela Arabia</a>
    <div class="topnav-links">{nav_inline}</div>
    <details class="topnav-menu" id="topnav-menu">
      <summary>Menu <span aria-hidden="true">&#9662;</span></summary>
      <div class="menu-panel">{nav_menu}</div>
    </details>
  </div>
</nav>

<header class="hero" id="top">
  <div class="wrap hero-inner">
    <img class="logo" src="{logo_src}" alt="Michaela, The Balanced Teach, @Middle_Teacher_Syndrome" width="560" height="561">
    <div class="hero-copy">
      <h1><span>Michaela</span> <span>Arabia</span></h1>
      <p class="tagline">The Balanced Teach</p>
      <p class="bio">{e(C.BIO)}</p>
      <nav class="socials" aria-label="Follow me">{socials("social-hero")}</nav>
      <a class="btn hero-claude" href="/free-claude-guide/">New to Claude? Get my FREE Claude Guide{ARROW}</a>
      <a class="brand-link" href="/mediakit/">Brands: work with me</a>
    </div>
  </div>
</header>

<main>
  <section class="wrap quick-wrap" aria-label="Search">
    <form class="search" role="search" id="search-form">
      <label for="q" class="search-label">Looking for something?</label>
      <div class="search-box">
        {SEARCH}
        <input id="q" type="search" placeholder="Try PBL, Claude, Poe, free, agenda slides" autocomplete="off">
        <button type="button" id="q-clear" class="search-clear" hidden>Clear</button>
      </div>
      <p class="search-status" id="q-status" aria-live="polite"></p>
    </form>
  </section>


  <div class="wrap duo hide-on-search">
  <section class="best" id="best-seller" aria-labelledby="best-h">
    <div class="best-box">
      <div class="best-side">
        <a class="best-cover" href="{e(bs["url"])}" target="_blank" rel="noopener"><img src="{img_src(bs["img"])}" alt="The Growing Project Based Learning Google Drive" loading="lazy"></a>
        {inside_link}
      </div>
      <div class="best-copy">
        <p class="eyebrow">{e(bs["eyebrow"])}</p>
        <h2 id="best-h" class="best-title">{e(bs["headline"])}</h2>
        <p>{e(bs["body"])}</p>
        <ul class="best-list">{bs_stats}</ul>
        {a(bs["url"], "Get the PBL Drive" + ARROW, "btn btn-huge")}
        <div class="week-reels"><p class="week-h">See these projects in my classroom</p>{"".join(a(u, f'<span class="peek-play">{PLAY}</span><span><b>{e(t)}</b> <i>{e(v)}</i></span>', "week-link") for u, t, v in bs["week_reels"])}</div>
      </div>
    </div>
  </section>


  <section class="best feature-toolkit" id="toolkit" aria-labelledby="toolkit-h">
    <div class="best-box">
      <div class="best-side">
        <a class="best-cover" href="{e(tk["url"])}" target="_blank" rel="noopener"><img src="{img_src(tk["img"])}" alt="{e(C.TOOLKIT_NAME)}" loading="lazy"></a>
        <div class="inside-row">{a(tk["tour"], f'<span class="peek-play">{PLAY}</span><span>Watch a video tour of the Drive</span>', "peek")}</div>
      </div>
      <div class="best-copy">
        <p class="eyebrow">{e(tk["eyebrow"])}</p>
        <h2 id="toolkit-h" class="best-title">{e(tk["headline"])}</h2>
        <p>{e(tk["body"])}</p>
        <ul class="best-list">{tk_list}</ul>
        {a(tk["url"], "Get the Toolkit Drive" + ARROW, "btn btn-huge")}
        {peek(tk["reel"])}
      </div>
    </div>
  </section>
  </div>

  <section class="wrap block claude-shop search-zone" id="claude" aria-labelledby="claude-h">
    <div class="hide-on-search">{head(csh["headline"], csh["sub"], "claude-h", eyebrow=csh["eyebrow"])}</div>
    <div class="claude-grid">{claude_cards}</div>
    <div class="claude-vids hide-on-search"><h3>See Claude in my classroom</h3><div class="cvid-row">{claude_vids}</div></div>
    <div class="claude-foot hide-on-search">
      <div class="claude-how"><h3>{e(csh["addon_title"])}</h3><ul>{addon_list}</ul></div>
      <div class="claude-free"><p class="eyebrow">Free for teachers</p><h3>New to Claude? Start here!</h3><p>My Free Claude Guide walks you through it step by step, with the exact prompts I use.</p>{a("/free-claude-guide/", "Open my Free Claude Guide" + ARROW, "btn")}</div>
    </div>
  </section>

  <section class="wrap block popular hide-on-search" id="popular" aria-labelledby="pop-h">
    {head("Teachers' Favorite Videos", "The ones you all keep saving and sharing.", "pop-h", eyebrow="Most loved")}
    <div class="spot-reels pop-reels">{pop_block}</div>
  </section>

  <section class="wrap fan hide-on-search" id="fan-favorite" aria-labelledby="fan-h">
    <div class="fan-box">
      <img class="fan-cover" src="{img_src(ff["img"])}" alt="" loading="lazy">
      <div class="fan-copy">
        <p class="eyebrow">{e(ff["eyebrow"])}</p>
        <h2 id="fan-h">{e(ff["headline"])}</h2>
        <p>{e(ff["body"])}</p>
        <div class="btn-row">{a(ff["url"], "Shop now" + ARROW, "btn")}{peek(ff["reel"])}</div>
      </div>
    </div>
  </section>

  <section class="wrap reviews-wrap hide-on-search" id="reviews" aria-labelledby="rev-h">
    <div class="block-head"><p class="eyebrow">Real 5-star reviews</p><h2 id="rev-h" class="section-title">What teachers are saying</h2><p class="block-sub">Straight from my Teachers Pay Teachers reviews.</p></div>
    <div class="reviews">{reviews}</div>
  </section>

  <section class="wrap block search-zone" id="shop" aria-labelledby="shop-h">
    {head("Shop the Classroom", "The units and projects I actually teach in my own middle school classroom. Tap any one to peek inside and see the price.", "shop-h", f'<nav class="chips hide-on-search" aria-label="Jump to">{shop_nav}</nav>')}
    {shop}
  </section>

  <section class="wrap block search-zone" aria-labelledby="teacher-h" id="teacher">
    {head("Teacher Guides", "Your complete toolkit for running your classroom, using AI with confidence, and beating burnout. Step-by-step guides I actually use, so you can get your evenings and weekends back.", "teacher-h", claude_cta + bts_cta, eyebrow="AI, planning, and burnout help")}
    <div class="grid">{teacher}</div>
  </section>

  <section class="wrap block search-zone" aria-labelledby="free-h" id="free">
    {head("Free Resources", "Totally free! Try these first and see if my style works for your kiddos.", "free-h")}
    <div class="grid">{free}</div>
  </section>

  <section class="spotlight search-zone" id="spotlight" aria-labelledby="spot-h">
    <div class="moon" aria-hidden="true"></div>{bats}
    <div class="wrap">
      <div class="spot-head hide-on-search">
        <p class="eyebrow eyebrow-glow">{e(sp["eyebrow"])}</p>
        <h2 id="spot-h" class="glow-title">{e(sp["headline"])}</h2>
        <p class="spot-body">{e(sp["body"])}</p>
        <div class="btn-row btn-row-center">{sp_buttons}</div>
      </div>
      <div class="spot-feature hide-on-search">
        <div class="reels-frame">
          <span class="reels-label">Peek inside my classroom</span>
          <div class="spot-reels">{reel_block}</div>
        </div>
        <div class="poe-gallery" aria-label="Poe portrait and illustrations">{gallery}</div>
      </div>
      <div class="grid grid-night">
        {spooky_cards}
      </div>
    </div>
  </section>

  <p class="wrap no-results" id="no-results" hidden>Hmm, nothing matches that yet. Try another word, or check my <a href="https://www.teacherspayteachers.com/store/middle-teacher-syndrome" target="_blank" rel="noopener">TPT store</a>.</p>

  <section class="wrap block more hide-on-search" id="find-me" aria-labelledby="more-h">
    {head("Find Me Everywhere", "My Amazon faves, my TPT store, and even more freebies.", "more-h")}
    <div class="quick-grid">{quick}</div>
  </section>

  <section class="wrap about hide-on-search" id="about" aria-labelledby="about-h">
    <img class="about-logo" src="{logo_src}" alt="" width="560" height="561">
    <div class="about-copy">
      <h2 id="about-h" class="section-title">Hi, I'm Michaela!</h2>
      {about}
      <nav class="socials" aria-label="Follow me">{socials("social-about")}</nav>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap foot-inner">
    <p class="foot-name">Michaela Arabia <span>The Balanced Teach</span></p>
    <nav class="socials" aria-label="Follow me">{socials("social-foot")}</nav>
    <p class="foot-small">@middle_teacher_syndrome &middot; &copy; 2026 Michaela Arabia</p>
  </div>
</footer>
<script>
{js}
</script>
{'' if MODE == "preview" else '<script async src="https://www.instagram.com/embed.js"></script>'}
'''


if __name__ == "__main__":
    MODE = sys.argv[1]
    out = build()
    assert "—" not in out and "–" not in out, "dash found"
    if MODE == "preview":
        p = pathlib.Path("/tmp/preview/balanced-teach.html")
        p.parent.mkdir(exist_ok=True)
        p.write_text(out)
        print(p, len(out))
    else:
        d = pathlib.Path(sys.argv[2])
        page = "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n" + out.replace("<header", "</head>\n<body>\n<header", 1) + "\n</body>\n</html>\n"
        (d / "index.html").write_text(page)
        (d / "logo.webp").write_bytes((ASSETS / "logo-560.webp").read_bytes())
        (d / "favicon.png").write_bytes((ASSETS / "favicon.png").read_bytes())
        (d / "covers").mkdir(exist_ok=True)
        for f in COVERS.glob("*.webp"):
            (d / "covers" / f.name).write_bytes(f.read_bytes())
        print("site written", d)
