"""Link-in-bio page (CNN/TMZ style), rebuilt from our own stories.
Config: data/linkinbio.json. Run from the repo root. Standard library only."""
import json, html, os
cfg = json.load(open("data/linkinbio.json", encoding="utf-8"))
e = lambda s: html.escape(str(s or ""), quote=True)
items = []
def add(title, url, img, date):
    if img and url: items.append({"t": title, "u": url, "i": img, "d": date or ""})
if os.path.exists("data/originated.json"):
    for a in json.load(open("data/originated.json", encoding="utf-8"))["articles"]:
        if a.get("signed_off_by") == "" : continue
        add(a.get("title", "").replace("PRESS RELEASE: ", ""), a.get("url"), a.get("image"), a.get("date"))
if os.path.exists("data/originals.json"):
    for a in json.load(open("data/originals.json", encoding="utf-8"))["articles"]:
        if a.get("status") == "published":
            add(a["title"], "story/%s.html" % a["slug"], a.get("image"), (a.get("published") or "")[:10])
if os.path.exists("data/press-releases.json"):
    for a in json.load(open("data/press-releases.json", encoding="utf-8"))["releases"]:
        if a.get("status") == "published":
            add(a["title"], "press/%s.html" % a["slug"], a.get("image"), "")
seen, grid, mine = set(), [], 0
for it in items:
    k = it["i"]
    if k in seen: continue
    if "Terry Bryant" in it["t"]:
        mine += 1
        if mine > cfg.get("max_own", 2): continue
    seen.add(k); grid.append(it)
grid = grid[: cfg.get("max", 24)]
c = cfg["colors"]
strip = "".join('<a href="%s"><img src="%s" alt="" loading="lazy"></a>' % (e(g["u"]), e(g["i"])) for g in grid[:8])
buttons = "".join('<a class="btn%s" href="%s"%s>%s</a>' % (" gold" if i == 0 else "", e(b["url"]),
          ' target="_blank" rel="noopener"' if b["url"].startswith("http") else "", e(b["label"])) for i, b in enumerate(cfg["buttons"]))
icons = {"instagram": "Instagram", "facebook": "Facebook", "youtube": "YouTube", "tiktok": "TikTok"}
social = "".join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (e(u), icons.get(k, k)) for k, u in cfg["social"].items() if u)
tiles = "".join('<a class="tile" href="%s"><img src="%s" alt="%s" title="%s" loading="lazy"></a>' % (e(g["u"]), e(g["i"]), e(g["t"]), e(g["t"])) for g in grid)
page = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(name)s | Links</title><meta name="description" content="%(tag)s"><meta name="robots" content="noindex">
<link rel="canonical" href="https://%(domain)s/linkinbio.html">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}body{background:%(bg)s;color:%(ink)s;font-family:Inter,Arial,sans-serif}
a{color:inherit;text-decoration:none}.w{max-width:620px;margin:0 auto}
header{text-align:center;padding:34px 20px 18px}.mono{display:inline-flex;align-items:center;justify-content:center;font-family:'Playfair Display',Georgia,serif;font-size:30px;color:%(accent)s}.logo{width:92px;height:92px;border-radius:50%%;border:2px solid %(accent)s;object-fit:cover;background:#000}
h1{font-family:'Playfair Display',Georgia,serif;font-size:30px;letter-spacing:.5px;margin-top:14px}
.tag{color:%(muted)s;font-size:14.5px;margin-top:6px;line-height:1.4}
.strip{position:relative;display:flex;gap:8px;overflow:hidden;height:210px;background:#000;padding:14px 0}
.strip a{flex:0 0 118px;border-radius:6px;overflow:hidden}.strip img{width:118px;height:182px;object-fit:cover;opacity:.75}
.this{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none}
.this b{font-family:'Playfair Display',Georgia,serif;font-size:21px;letter-spacing:1px;color:#fff;text-align:center;padding:12px 18px;background:rgba(0,0,0,.72);border-top:1px solid %(accent)s;border-bottom:1px solid %(accent)s;white-space:nowrap}
.this b em{font-style:normal;color:%(accent)s}
.btns{padding:20px 18px 6px;display:grid;gap:11px}.btn{display:block;text-align:center;border:1.5px solid %(accent)s;border-radius:10px;padding:15px;font-weight:600;font-size:16px;letter-spacing:.3px}
.btn.gold{background:%(grad)s;color:#0a0a0a;border:0}h1{background:%(grad)s;-webkit-background-clip:text;background-clip:text;color:transparent}.soc{display:flex;justify-content:center;gap:20px;padding:14px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:%(muted)s}
.soc a:hover{color:%(accent)s}.hint{text-align:center;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:%(muted)s;padding:16px 0 10px;border-top:1px solid %(line)s}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:3px}.tile{position:relative;aspect-ratio:4/5;overflow:hidden;background:#111}
.tile img{width:100%%;height:100%%;object-fit:cover;transition:transform .3s}.tile:hover img{transform:scale(1.04)}
.tile img[src$="make-the-night-move-cover.jpg"]{object-fit:contain;background:#12061f}
.tile span{position:absolute;left:0;right:0;bottom:0;padding:26px 7px 7px;font-size:11.5px;font-weight:600;line-height:1.25;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.88));display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
footer{text-align:center;color:%(muted)s;font-size:12px;padding:26px 16px 40px}
</style></head><body><div class="w">
<header>%(logo)s<h1>%(name)s</h1><p class="tag">%(tag)s</p></header>
<div class="strip">%(strip)s<div class="this"><b>THIS IS <em>%(short)s</em></b></div></div>
<div class="btns">%(buttons)s</div><div class="soc">%(social)s</div>
<p class="hint">Tap a photo to read the story</p><div class="grid">%(tiles)s</div>
<footer>&copy; 2026 %(name)s &middot; <a href="./">%(domain)s</a></footer></div></body></html>"""
out = page % dict(name=e(cfg["name"]), short=e(cfg.get("short", cfg["name"])), tag=e(cfg["tagline"]), domain=cfg["domain"], logo=('<img class="logo" src="%s" alt="">' % e(cfg["logo"])) if cfg.get("logo") else '<div class="logo mono">%s</div>' % e(cfg.get("mono","")),
       bg=c["bg"], ink=c["ink"], accent=c["accent"], grad=c.get("grad", c["accent"]), muted=c["muted"], line=c["line"], strip=strip, buttons=buttons, social=social, tiles=tiles)
os.makedirs(os.path.dirname(cfg["out"]) or ".", exist_ok=True)
open(cfg["out"], "w", encoding="utf-8").write(out)
print("linkinbio:", cfg["out"], len(grid), "tiles")

# ---- The brand shop page (merch + the brand's own publishing). Opens as "first drop coming".
sh = cfg.get("shop")
if sh:
    now = "".join('<a class="btn" href="%s"%s>%s</a>' % (e(b["url"]), ' target="_blank" rel="noopener"' if b["url"].startswith("http") else "", e(b["label"])) for b in sh.get("now", []))
    cats = "".join("<li>%s</li>" % e(x) for x in sh["coming"])
    shop = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Shop %(name)s</title><meta name="description" content="The official %(name)s shop: merch and %(name)s Publishing.">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;padding:0}body{background:%(bg)s;color:%(ink)s;font-family:Inter,Arial,sans-serif;text-align:center}a{color:inherit;text-decoration:none}
.w{max-width:620px;margin:0 auto;padding:48px 20px}.k{letter-spacing:.3em;font-size:12px;color:%(accent)s;text-transform:uppercase}
h1{font-family:'Playfair Display',Georgia,serif;font-size:40px;margin:14px 0 10px}p{color:%(muted)s;line-height:1.6}
ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:30px 0}li{border:1px solid %(line)s;border-radius:10px;padding:18px 10px;font-weight:600}
.btn{display:block;border:1.5px solid %(accent)s;border-radius:10px;padding:15px;font-weight:600;margin-top:11px}.btn.gold{background:%(grad)s;color:#0a0a0a;border:0}h1{background:%(grad)s;-webkit-background-clip:text;background-clip:text;color:transparent}
h2{font-family:'Playfair Display',Georgia,serif;font-size:22px;margin:34px 0 4px}</style></head><body><div class="w">
<p class="k">The official shop</p><h1>%(name)s</h1><p>%(pitch)s</p>
<ul>%(cats)s</ul>
<a class="btn gold" href="%(alert)s" target="_blank" rel="noopener">Get first-drop alerts on Instagram</a>
%(nowh)s%(now)s
<p style="margin-top:34px;font-size:13px"><a href="linkinbio.html">&larr; Back</a> &middot; <a href="./">%(domain)s</a></p></div></body></html>"""
    open(sh["out"], "w", encoding="utf-8").write(shop % dict(name=e(cfg["name"]), pitch=e(sh["pitch"]), cats=cats, alert=e(sh["alert"]), now=now,
        nowh="<h2>Available now</h2>" if now else "", domain=cfg["domain"], bg=c["bg"], ink=c["ink"], accent=c["accent"], grad=c.get("grad", c["accent"]), muted=c["muted"], line=c["line"]))
    print("shop:", sh["out"])
