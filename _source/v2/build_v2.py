"""Build the Dec 2026 homepage (index.html) from Main.dc.html, the design file.

Edit Main.dc.html (copy, products, reviews, links all live in it), then run:
    python3 _source/v2/build_v2.py
It renders the template to static HTML and adds a small script for search, shop tabs and the menu.
Images: covers/ (product covers), img/ (classroom photos and Claude covers), logo.webp.
"""
import html, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
SRC = (HERE / "Main.dc.html").read_text()
IMAP = json.loads((HERE / "images.json").read_text())  # blob id -> site path

# 1. data from the design file's own logic (default state)
js = r"""
const s=require('fs').readFileSync(process.argv[1],'utf8');
const m=s.match(/class Component[\s\S]*?\n}\n/);
const C=new Function('DCLogic',m[0]+';return Component')(class{constructor(p){this.props=p||{}}setState(o){Object.assign(this.state,o)}});
const c=new C({});const v=c.renderVals();
v.allGroups=JSON.parse(m[0].match(/const S = (\[[\s\S]*?\]);\n/)[1]);
for (const k in v) if (typeof v[k]==='function') delete v[k];
process.stdout.write(JSON.stringify(v));
"""
V = json.loads(subprocess.check_output(["node", "-e", js, str(HERE / "Main.dc.html")]))

# shop: render every group, the first one visible; tabs carry the group key
groups = []
for i, g in enumerate(V["allGroups"]):
    items = [dict(p, hasImg=bool(p["img"]), noImg=not p["img"], hasTags=bool(p["tags"]), hasR=bool(p["r"])) for p in g["items"]]
    groups.append(dict(id="g-" + g["id"], key=g["id"], name=g["name"], tint=g["tint"], items=items, hide="" if i == 0 else "hidden"))
V["shown"] = groups
V["tabs"] = [dict(name=g["name"], key=g["key"], bg="#111" if i == 0 else g["tint"], fg="#fff" if i == 0 else "#111", tint=g["tint"]) for i, g in enumerate(groups)]
V["menuOpen"] = False
V["q"] = ""
V["reelLoop"] = V["claudeReels"] + V["claudeReels"]
V["monthLoop"] = V["month"] + V["month"]

# search index for the dropdown: every product, section and video, one entry per title
def low(*a): return " ".join(x for x in a if x).lower()
IDX, seen = [], set()
def add(t, u, sec, img="", k=""):
    if t in seen: return
    seen.add(t); IDX.append(dict(t=t, u=u, s=sec, i=img, k=low(t, sec, k)))
for p in V["products"]: add(p["t"], p["u"], "Claude for teachers", p["img"], "claude ai " + p["hook"] + " " + p["d"] + " " + p.get("kw", ""))
add("My CLAUDE Package", "https://mrsarabiarocks.thrivecart.com/claude-package/", "Bundles", "covers/claude-package.webp", "claude ai all guides bundle package deal")
add("The Everything Bundle", "https://mrsarabiarocks.thrivecart.com/everything-bundle/", "Bundles", "covers/everything-bundle.webp", "claude ai pbl toolkit drive all bundle package deal")
add("Free Claude Guide", "/free-claude-guide/", "Free", "", "claude ai free guide prompts beginner")
add("Learn Claude With Me in 10 Days", "/learn-claude-in-10-days/", "Free", "", "claude ai free 10 day challenge course beginner prompts")
for m in V["month"]: add(m["t"], m["u"], "January: Black Excellence Month", m["img"], m["d"] + " black history excellence")
for g in V["allGroups"]:
    for p in g["items"]: add(p["t"], p["u"], g["name"], p["img"], p["k"])
for q in V["quick"]: add(q["t"], q["u"], "Quick links", "", q["s"])
for r in V["claudeReels"]: add(r["t"], r["u"], "Video", r["img"], "claude reel video instagram")
for t, u, k in [("PBL Drive + Best Sellers", "#favorites", "pbl project based learning drive best seller"), ("Teacher Toolkit Drive", "#favorites", "toolkit drive back to school"),
                ("Reviews", "#reviews", "reviews"), ("About Michaela", "#about", "about me"), ("Brands: work with me", "/mediakit/", "brands media kit ugc partnership")]:
    add(t, u, "On this page", "", k)
for e in IDX:
    if e["i"].startswith("/_blob/"): e["i"] = IMAP[e["i"][7:]]

# 2. template pieces
helmet = re.search(r"<helmet>(.*?)</helmet>", SRC, re.S).group(1)
body = re.search(r"</helmet>(.*?)</x-dc>", SRC, re.S).group(1)

# 3. swap stateful bits for static hooks the script below drives
rep = [
    ('<button type="button" onClick="{{toggleMenu}}" aria-expanded="{{menuOpen}}"', '<button type="button" id="menu-btn" aria-expanded="false" aria-controls="menu-panel"'),
    ('<sc-if value="{{menuOpen}}" hint-placeholder-val="{{ false }}">\n<nav aria-label="All sections"', '<sc-if value="{{true}}">\n<nav id="menu-panel" hidden aria-label="All sections"'),
    (' onClick="{{closeMenu}}"', ' class="menu-link"'),
    (' onSubmit="{{noSubmit}}"', ' id="search-form"'),
    ('value="{{q}}" onChange="{{onQ}}" ', ''),
    ('<sc-if value="{{searching}}" hint-placeholder-val="{{ false }}"><button type="button" onClick="{{clearQ}}"', '<sc-if value="{{true}}"><button type="button" id="q-clear" hidden'),
    ('onClick="{{g.pick}}" style="background: {{g.bg}}; color: {{g.fg}};', 'data-g="{{g.key}}" data-tint="{{g.tint}}" style="background: {{g.bg}}; color: {{g.fg}};'),
    ('<div id="{{g.id}}" style="margin-bottom: 36px">', '<div id="{{g.id}}" class="shopgrp" data-g="{{g.key}}" {{g.hide}} style="margin-bottom: 36px">'),
    ('<article class="pcard">', '<article class="pcard" data-t="{{p.t}}" data-k="{{p.k}}">'),
    ('<sc-if value="{{noResults}}" hint-placeholder-val="{{ false }}"><p ', '<sc-if value="{{true}}"><p id="no-results" hidden '),
]
for a, b in rep:
    if a not in body:
        sys.exit("template changed, can't find: " + a[:60])
    body = body.replace(a, b)


# 4. tiny renderer for {{holes}}, <sc-for> and <sc-if>
def look(path, ctx):
    path = path.strip()
    if path in ("true", "false"):
        return path == "true"
    for scope in ctx:
        cur, ok = scope, True
        for part in path.split("."):
            if isinstance(cur, dict) and part in cur:
                cur = cur[part]
            else:
                ok = False
                break
        if ok:
            return cur
    raise KeyError(path)


def holes(text, ctx):
    def sub(m):
        v = look(m.group(1), ctx)
        if isinstance(v, bool):
            v = "true" if v else "false"
        return html.escape(str(v), quote=True)
    return re.sub(r"\{\{\s*([^}]+?)\s*\}\}", sub, text)


TAG = re.compile(r"<(/?)(sc-for|sc-if)\b([^>]*)>")


def render(text, ctx):
    out, pos = [], 0
    while True:
        m = TAG.search(text, pos)
        if not m:
            out.append(holes(text[pos:], ctx))
            return "".join(out)
        out.append(holes(text[pos:m.start()], ctx))
        name, attrs = m.group(2), m.group(3)
        depth, j = 1, m.end()
        while depth:
            n = TAG.search(text, j)
            if n.group(2) == name:
                depth += -1 if n.group(1) else 1
            j = n.end()
        inner = text[m.end():n.start()]
        if name == "sc-for":
            lst = look(re.search(r'list="\{\{([^}]+)\}\}"', attrs).group(1), ctx)
            var = re.search(r'as="(\w+)"', attrs).group(1)
            out.append("".join(render(inner, [{var: item}] + ctx) for item in lst))
        else:
            if look(re.search(r'value="\{\{([^}]+)\}\}"', attrs).group(1), ctx):
                out.append(render(inner, ctx))
        pos = j


page_body = render(body, [V])
page_body = re.sub(r"/_blob/([0-9a-f]+)", lambda m: IMAP[m.group(1)], page_body)
helmet = re.sub(r"/_blob/([0-9a-f]+)", lambda m: IMAP[m.group(1)], helmet)
assert "{{" not in page_body and "onClick" not in page_body and "_blob" not in page_body

SCRIPT = r"""
(function(){
  var input=document.getElementById('q'), clear=document.getElementById('q-clear'), drop=document.getElementById('q-drop'), form=document.getElementById('search-form');
  function esc(x){return x.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function run(){
    var words=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    clear.hidden=!words.length;
    if(!words.length){drop.hidden=true;drop.innerHTML='';return;}
    var hits=SEARCH.filter(function(e){return words.every(function(w){return e.k.indexOf(w)!==-1;});});
    if(!hits.length){drop.innerHTML='<p style="margin:0;padding:16px 18px;font-weight:700">Hmm, nothing matches that yet. Try another word, or check my <a href="https://www.teacherspayteachers.com/store/middle-teacher-syndrome">TPT store</a>.</p>';drop.hidden=false;return;}
    drop.innerHTML='<p style="margin:0;padding:10px 16px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#555;border-bottom:1px solid #eee">'+hits.length+(hits.length===1?' match':' matches')+'</p>'+hits.map(function(e){
      var ext=/^https?:/.test(e.u);
      return '<a class="q-hit" href="'+esc(e.u)+'"'+(ext?' target="_blank" rel="noopener"':'')+' style="display:flex;align-items:center;gap:12px;padding:10px 16px;text-decoration:none;color:#111;border-bottom:1px solid #eee">'+
        (e.i?'<img src="'+esc(e.i)+'" alt="" loading="lazy" style="width:44px;height:44px;object-fit:cover;border:1.5px solid #111;flex:none">':'<span style="width:44px;height:44px;flex:none;border:1.5px solid #111;background:#FDE0F0"></span>')+
        '<span style="display:flex;flex-direction:column;gap:2px"><strong style="font-size:15px">'+esc(e.t)+'</strong><span style="font-size:13px;color:#555">'+esc(e.s)+'</span></span></a>';
    }).join('');
    drop.hidden=false;
  }
  input.addEventListener('input',run);
  input.addEventListener('focus',run);
  form.addEventListener('submit',function(e){e.preventDefault();var f=drop.querySelector('.q-hit');if(f)f.focus();});
  clear.addEventListener('click',function(){input.value='';run();input.focus();});
  document.addEventListener('click',function(e){if(!form.contains(e.target))drop.hidden=true;});
  input.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){var f=drop.querySelector('.q-hit');if(f){e.preventDefault();f.focus();}}});
  drop.addEventListener('keydown',function(e){var a=document.activeElement;if(e.key==='ArrowDown'&&a.nextElementSibling){e.preventDefault();a.nextElementSibling.focus();}if(e.key==='ArrowUp'){e.preventDefault();var p=a.previousElementSibling;(p&&p.classList.contains('q-hit')?p:input).focus();}});
  var groups=[].slice.call(document.querySelectorAll('.shopgrp')), tabs=[].slice.call(document.querySelectorAll('button[data-g]'));
  function pick(key){groups.forEach(function(g){g.hidden=g.getAttribute('data-g')!==key;});tabs.forEach(function(t){var on=t.getAttribute('data-g')===key;t.style.background=on?'#111':t.getAttribute('data-tint');t.style.color=on?'#fff':'#111';t.setAttribute('aria-pressed',on?'true':'false');});}
  tabs.forEach(function(t){t.addEventListener('click',function(){pick(t.getAttribute('data-g'));});});
  if(groups.length)pick(groups[0].getAttribute('data-g'));
  var btn=document.getElementById('menu-btn'), panel=document.getElementById('menu-panel');
  function setMenu(open){panel.hidden=!open;btn.setAttribute('aria-expanded',open?'true':'false');}
  btn.addEventListener('click',function(e){e.stopPropagation();setMenu(panel.hidden);});
  [].slice.call(document.querySelectorAll('.menu-link')).forEach(function(a){a.addEventListener('click',function(){setMenu(false);});});
  document.addEventListener('click',function(e){if(!panel.hidden&&!panel.contains(e.target)&&e.target!==btn)setMenu(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){setMenu(false);drop.hidden=true;}});
})();
"""

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Michaela Arabia: The Balanced Teach</title>
<meta name="description" content="Middle school ELA and history units, PBL, Claude and AI tools for teachers, and freebies from Michaela Arabia, The Balanced Teach. 17 years in the classroom.">
<link rel="icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{helmet.strip()}
<style>
html{{scroll-behavior:smooth}}#q::-webkit-search-cancel-button{{display:none}}.reel-track{{animation-duration:45s}}.rthumb:hover span{{text-decoration:underline}}.q-hit:hover,.q-hit:focus{{background:#FDEAF5;outline:none}}[hidden]{{display:none !important}}
@media (prefers-reduced-motion: reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
{page_body.strip()}
<script>var SEARCH={json.dumps(IDX).replace("</", "<\\/")};{SCRIPT}</script>
</body>
</html>
"""
assert "\u2014" not in page and "\u2013" not in page, "dash found"
(ROOT / "index.html").write_text(page)
print("index.html written", len(page))
