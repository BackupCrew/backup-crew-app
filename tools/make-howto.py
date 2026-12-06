# Builds the app's how-to page (www/how-to.html + www/howto/) from the website repo.
# Run from the app repo:  python3 tools/make-howto.py ../backupcrew-website
import sys, os, re, shutil
site = sys.argv[1] if len(sys.argv) > 1 else "../backupcrew-website"
s = open(os.path.join(site, "how-to.html"), encoding="utf-8").read()
def cut(a, b):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + s[j:]
cut('<h2 id="get">', '<h2 id="call">')                       # no "Get the app" inside the app
s = s.replace(' <a href="#get">Get the app</a>', '')
s = s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">',
              '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
s = s.replace('<a href="/"><img src="icon-192.png" alt="">&#8592; Home</a>',
              '<a href="index.html"><img src="icon-192.png" alt="">&#8592; Back to the app</a>')
s = s.replace('.homebar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;padding:10px ',
              '.homebar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;padding-top:calc(10px + var(--safe-area-inset-top,env(safe-area-inset-top,0px)));padding-bottom:10px;padding-inline:')
s = re.sub(r'padding-inline:max\(([^;]*?)\);', lambda m: 'padding-inline:max(%s);' % m.group(1), s)
s = s.replace('href="privacy.html"', 'href="https://backupcrew.org/privacy.html"')
s = s.replace('href="child-safety.html"', 'href="https://backupcrew.org/child-safety.html"')
s = s.replace('main{max-width:760px;margin:0 auto;padding:32px 20px 64px}',
              'main{max-width:760px;margin:0 auto;padding:32px 20px calc(64px + var(--safe-area-inset-bottom,env(safe-area-inset-bottom,0px)))}')
assert 'id="get"' not in s
open("www/how-to.html", "w", encoding="utf-8").write(s)
used = sorted(set(re.findall(r'howto/[A-Za-z0-9/_-]+\.(?:jpg|webp|mp3|png)', s)))
if os.path.isdir("www/howto"): shutil.rmtree("www/howto")
for u in used:
    os.makedirs(os.path.dirname("www/" + u), exist_ok=True); shutil.copy(os.path.join(site, u), "www/" + u)
print("how-to page built with", len(used), "files")
