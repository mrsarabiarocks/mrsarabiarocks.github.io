"""Build /learn-claude-in-10-days/ from _source/v2/learn-claude.html (all the words live there).

    python3 _source/v2/learn_page.py
The giveaway (Day 1 entry box, finish box, rules page) only appears once BOTH Kit form numbers are filled in:
ENTER_FORM = form people fill in after Day 1.  FINISH_FORM = form people fill in after all 10 days (draw the winner from this one).
    python3 _source/v2/learn_page.py preview OUTFOLDER   makes a private preview with pretend forms.
"""
import hashlib, pathlib, re, sys

ENTER_FORM = "10376471"
FINISH_FORM = "10376494"
PREVIEW = sys.argv[1:2] == ["preview"]
GIVEAWAY = PREVIEW or bool(ENTER_FORM and FINISH_FORM)

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
URL = "https://mrsarabiarocks.com/learn-claude-in-10-days/"
DESC = "Free for teachers: one small Claude lesson a day for 10 days, about 10 minutes each, with prompts to copy. From Michaela Arabia, The Balanced Teach."

# reuse the shared header without re-theming the other pages
src = (HERE / "theme_pages.py").read_text().split("for rel, (cls, subs) in PAGES.items():")[0]
ns = {"__file__": str(HERE / "theme_pages.py")}
exec(src, ns)

s = (HERE / "learn-claude.html").read_text()

def sub(pat, new, flags=re.S):
    global s
    s, n = re.subn(pat, lambda m: new, s, count=1, flags=flags)
    assert n == 1, pat

sub(r'<html lang="en">', '<html lang="en" class="t26-learn">')
sub(r'<meta name="claude:search"[^>]*>', f'''<meta name="description" content="{DESC}">
<meta property="og:type" content="website">
<meta property="og:title" content="Learn Claude With Me in 10 Days">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://mrsarabiarocks.com/img/cover-th.webp">
<meta property="og:url" content="{URL}">
<link rel="icon" href="/favicon.png">
<link rel="stylesheet" href="/theme-2026.css?v={ns["VER"]}">''')
sub(r'</head>', '<style>.t26-learn .t26-menu-btn{background:#D97757;color:#111}</style></head>')
subs = [("Pick your day", "#days"), ("The Teacher Helper Project", "#teacher-helper")]
sub(r'<header class="hd">.*?</header>', ns["header"](subs))
sub(r'<div class="top">', '<div class="top" id="days">')
sub(r'<section class="end">', '<section class="end" id="teacher-helper">')

sub(r'<form id="signup">.*?</form>\s*<p class="fine".*?</p>', '<a class="btn" href="#day-1">Start Day 1</a>\n<p class="fine">Everything is right here on this page, so save it and come back each day.</p>')
if GIVEAWAY:
    for tok, num in (("@ENTER@", ENTER_FORM), ("@FINISH@", FINISH_FORM)):
        assert PREVIEW or num.isdigit()
        s = s.replace(f'action="{tok}"', 'action="#" data-preview="1"' if PREVIEW else f'action="https://app.kit.com/forms/{num}/subscriptions"')
    s = s.replace("<!--give-->", "").replace("<!--/give-->", "")
else:
    s = re.sub(r"<!--give-->.*?<!--/give-->", "", s, flags=re.S)
sub(r"\$\('signup'\)\.onsubmit=.*?\};\n", "")
sub(r'</body>', ns["SCRIPT"] + "</body>")

s = s.replace("img/DZdWKfXh55X.jpg", "/img/reels/DZdWKfXh55X.jpg").replace("img/logo-orange.webp", "/logo-orange.webp")
s = s.replace("img/teacher-helper-page.jpg", "/free-claude-guide/img/teacher-helper-page.jpg")
s = re.sub(r'(["(])img/', r"\1/img/", s)

RULES = HERE / "learn-rules.html"
r = RULES.read_text().replace("@HEADER@", ns["header"]([])).replace("@SCRIPT@", ns["SCRIPT"]).replace("@VER@", ns["VER"])
assert "\u2014" not in r
for p in set(re.findall(r'["(](/[\w./-]+\.(?:webp|jpg|png|css))', s)):
    assert (ROOT / p.lstrip("/")).exists(), p
assert "Preview only" not in s and "\u2014" not in s
if PREVIEW:
    out = pathlib.Path(sys.argv[2]); (out / "rules").mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(s); (out / "rules" / "index.html").write_text(r)
else:
    out = ROOT / "learn-claude-in-10-days"; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(s)
    if GIVEAWAY:
        (out / "rules").mkdir(exist_ok=True); (out / "rules" / "index.html").write_text(r)
print("built", out, "giveaway on" if GIVEAWAY else "giveaway off")
