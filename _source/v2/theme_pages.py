"""Give the Free Claude Guide and the media kit the Dec 2026 homepage look.

Run AFTER building the guide (python3 _source/guide.py .) and after any media kit edit:
    python3 _source/v2/theme_pages.py
It adds the homepage header + Menu, the fonts, and /theme-2026.css to each page.
Safe to run again: it replaces its own earlier additions.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
import hashlib
VER = hashlib.md5((ROOT / "theme-2026.css").read_bytes()).hexdigest()[:8]  # new link whenever the css changes, so browsers reload it
HOME = (ROOT / "index.html").read_text()

# social icons copied from the homepage header so they always match
SOC = re.findall(r'<a class="soc" href="([^"]+)" aria-label="([^"]+)"[^>]*>(<svg.*?</svg>)</a>', re.search(r"<header .*?</header>", HOME, re.S).group(0), re.S)
assert len(SOC) == 4, SOC

MAIN = [("Home", "/"), ("PBL Drive + Best Sellers", "/#favorites"), ("My Claude Stuff", "/#new"), ("Learn Claude in 10 Days (free)", "/learn-claude-in-10-days/"), ("Short Story Must-Have List", "/short-stories/"), ("Free Claude Guide", "/free-claude-guide/"),
        ("January: Black Excellence Month", "/#month"), ("Shop the Classroom", "/#shop"), ("Reviews", "/#reviews"), ("Brands: work with me", "/mediakit/")]
PAGES = {
    "free-claude-guide/index.html": ("t26-guide", [("Try these free", "#try"), ("Free Claude stuff + videos", "#free-stuff"), ("Watch it, then get it", "#watch"),
                                                  ("My Claude products", "#claude-products"), ("The Teacher Helper Project", "#teacher-helper"), ("What's inside", "#inside"), ("More Claude guides", "#shop-claude"), ("Follow me", "#follow")]),
    "mediakit/index.html": ("t26-kit", [("About me", "#about"), ("Brands I've worked with", "#brands"), ("My videos", "#videos"), ("What I offer", "#services"), ("Work with me", "#contact")]),
}
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Titan+One&family=Pacifico&family=Inter:wght@400;600;800&display=swap">'
SCRIPT = """<script>(function(){var b=document.getElementById('t26-btn'),p=document.getElementById('t26-panel');function s(o){p.hidden=!o;b.setAttribute('aria-expanded',o?'true':'false');}
b.addEventListener('click',function(e){e.stopPropagation();s(p.hidden);});[].forEach.call(p.querySelectorAll('a'),function(a){a.addEventListener('click',function(){s(false);});});
document.addEventListener('click',function(e){if(!p.hidden&&!p.contains(e.target)&&e.target!==b)s(false);});document.addEventListener('keydown',function(e){if(e.key==='Escape')s(false);});})();</script>"""


def header(subs):
    soc = "".join(f'<a href="{u}" aria-label="{l}" target="_blank" rel="noopener">{svg}</a>' for u, l, svg in SOC)
    links = "".join(f'<a class="main" href="{u}">{t}</a>' for t, u in MAIN)
    links += "".join(f'<a href="{u}">On this page: {t}</a>' for t, u in subs)
    return (f'<header class="t26-hdr"><div class="t26-wrap"><a class="t26-name" href="/"><span class="t26-scr">Michaela</span><span class="t26-tag">The Balanced Teach</span></a>'
            f'<div class="t26-right"><div class="t26-soc">{soc}</div><button type="button" class="t26-menu-btn" id="t26-btn" aria-expanded="false" aria-controls="t26-panel">Menu &#9662;</button></div></div>'
            f'<nav class="t26-panel" id="t26-panel" hidden aria-label="All sections">{links}</nav></header>')


for rel, (cls, subs) in PAGES.items():
    f = ROOT / rel
    s = f.read_text()
    s = re.sub(r"<!--t26-->.*?<!--/t26-->", "", s, flags=re.S)       # undo an earlier run
    s = re.sub(r'<html([^>]*?) class="t26-[a-z]+"', r"<html\1", s)
    s = re.sub(r"<html", f'<html class="{cls}"', s, count=1)
    s = s.replace("</head>", f'<!--t26-->{FONTS}<link rel="stylesheet" href="/theme-2026.css?v={VER}"><!--/t26-->\n</head>', 1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "<!--t26-->" + header(subs) + "<!--/t26-->", s, count=1)
    vid = '<!--t26--><video class="t26-bgvid" aria-hidden="true" autoplay muted loop playsinline preload="auto" poster="/img/hero-poster.jpg" src="/img/hero-loop.mp4"></video><div class="t26-bgshade" aria-hidden="true"></div><!--/t26-->'
    if cls == "t26-guide":
        s, n = re.subn(r'(<header class="hero guide-hero"[^>]*>)', lambda m: m.group(1) + vid, s, count=1)
        assert n == 1, rel
    s = s.replace("</body>", f"<!--t26-->{SCRIPT}<!--/t26-->\n</body>", 1)
    assert "\u2014" not in s.split("<!--t26-->", 1)[1].split("<!--/t26-->")[0]
    f.write_text(s)
    print("themed", rel)
