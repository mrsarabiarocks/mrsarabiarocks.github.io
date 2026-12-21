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
    ('<sc-if value="{{searching}}" hint-placeholder-val="{{ false }}"><p ', '<sc-if value="{{true}}"><p id="q-status" hidden '),
    ('{{resultLine}}', '<span id="q-count"></span>'),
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
  var input=document.getElementById('q'), clear=document.getElementById('q-clear'), status=document.getElementById('q-status'),
      count=document.getElementById('q-count'), none=document.getElementById('no-results'), form=document.getElementById('search-form');
  var groups=[].slice.call(document.querySelectorAll('.shopgrp')), tabs=[].slice.call(document.querySelectorAll('button[data-g]'));
  var active=groups.length?groups[0].getAttribute('data-g'):'';
  function paintTabs(searching){tabs.forEach(function(t){var on=!searching&&t.getAttribute('data-g')===active;t.style.background=on?'#111':t.getAttribute('data-tint');t.style.color=on?'#fff':'#111';t.setAttribute('aria-pressed',on?'true':'false');});}
  function run(){
    var words=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean), searching=words.length>0, seen={}, shown=0;
    groups.forEach(function(g){
      var any=false;
      [].slice.call(g.querySelectorAll('.pcard')).forEach(function(c){
        var ok;
        if(!searching){ok=true;}
        else{var k=c.getAttribute('data-k'),t=c.getAttribute('data-t');ok=words.every(function(w){return k.indexOf(w)!==-1;})&&!seen[t];if(ok){seen[t]=1;shown++;}}
        c.hidden=!ok; if(ok)any=true;
      });
      g.hidden=searching?!any:g.getAttribute('data-g')!==active;
    });
    clear.hidden=!searching; status.hidden=!searching; none.hidden=!(searching&&shown===0);
    count.textContent=shown===1?'1 match.':shown+' matches.';
    paintTabs(searching);
  }
  tabs.forEach(function(t){t.addEventListener('click',function(){active=t.getAttribute('data-g');input.value='';run();});});
  input.addEventListener('input',run);
  form.addEventListener('submit',function(e){e.preventDefault();run();document.getElementById('shop').scrollIntoView();});
  clear.addEventListener('click',function(){input.value='';run();input.focus();});
  paintTabs(false);
  var btn=document.getElementById('menu-btn'), panel=document.getElementById('menu-panel');
  function setMenu(open){panel.hidden=!open;btn.setAttribute('aria-expanded',open?'true':'false');}
  btn.addEventListener('click',function(e){e.stopPropagation();setMenu(panel.hidden);});
  [].slice.call(document.querySelectorAll('.menu-link')).forEach(function(a){a.addEventListener('click',function(){setMenu(false);});});
  document.addEventListener('click',function(e){if(!panel.hidden&&!panel.contains(e.target)&&e.target!==btn)setMenu(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false);});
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
html{{scroll-behavior:smooth}}[hidden]{{display:none !important}}
@media (prefers-reduced-motion: reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
{page_body.strip()}
<script>{SCRIPT}</script>
</body>
</html>
"""
assert "\u2014" not in page and "\u2013" not in page, "dash found"
(ROOT / "index.html").write_text(page)
print("index.html written", len(page))
