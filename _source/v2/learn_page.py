"""Build /learn-claude-in-10-days/ from _source/v2/learn-claude.html (all the words live there).

    python3 _source/v2/learn_page.py
KIT_FORM_ID: leave "" and the page shows a Start Day 1 button instead of an email box.
Put the number of the Kit form here and the email box appears and sends sign-ups to Kit.
"""
import hashlib, pathlib, re, sys

KIT_FORM_ID = ""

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

if KIT_FORM_ID:
    assert KIT_FORM_ID.isdigit()
    s = s.replace('<form id="signup">', f'<form id="signup" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">')
    s = s.replace('<input id="email" type="email"', '<input id="email" name="email_address" type="email"')
else:
    sub(r'<form id="signup">.*?</form>\s*<p class="fine".*?</p>', '<a class="btn" href="#day-1">Start Day 1</a>\n<p class="fine">No sign-up needed. Everything is right here on this page, so save it and come back each day.</p>')
sub(r"\$\('signup'\)\.onsubmit=.*?\};\n", "")
sub(r'</body>', ns["SCRIPT"] + "</body>")

s = s.replace("img/DZdWKfXh55X.jpg", "/img/reels/DZdWKfXh55X.jpg").replace("img/logo-orange.webp", "/logo-orange.webp")
s = s.replace("img/teacher-helper-page.jpg", "/free-claude-guide/img/teacher-helper-page.jpg")
s = re.sub(r'(["(])img/', r"\1/img/", s)

for p in set(re.findall(r'["(](/[\w./-]+\.(?:webp|jpg|png|css))', s)):
    assert (ROOT / p.lstrip("/")).exists(), p
assert "Preview only" not in s and "\u2014" not in s
out = ROOT / "learn-claude-in-10-days" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(s)
print("built", out)
