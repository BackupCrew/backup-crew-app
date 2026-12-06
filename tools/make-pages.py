# Builds the app's own copies of the website pages so the app never opens backupcrew.org:
#   www/how-to.html (+ www/howto/), www/privacy.html, www/child-safety.html
# Run from the app repo:  python3 tools/make-pages.py ../backupcrew-website
import sys, os, re, shutil
site = sys.argv[1] if len(sys.argv) > 1 else "../backupcrew-website"

def common(s):
    s = s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">',
                  '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
    s = s.replace('<a href="/"><img src="icon-192.png" alt="">&#8592; Home</a>',
                  '<a href="index.html"><img src="icon-192.png" alt="">&#8592; Back to the app</a>')
    s = s.replace('.homebar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;padding:10px ',
                  '.homebar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:10px;padding-top:calc(10px + var(--safe-area-inset-top,env(safe-area-inset-top,0px)));padding-bottom:10px;padding-inline:')
    s = re.sub(r'(main\{max-width:\d+px;margin:0 auto;padding:32px 20px )64px\}',
               r'\1calc(64px + var(--safe-area-inset-bottom,env(safe-area-inset-bottom,0px)))}', s)
    # links between the bundled pages stay inside the app
    for page in ("privacy.html", "child-safety.html", "how-to.html"):
        s = s.replace('href="https://backupcrew.org/%s"' % page, 'href="%s"' % page)
    s = s.replace('<a href="https://backupcrew.org">backupcrew.org</a>', 'backupcrew.org')
    s = s.replace('<a href="https://elevenlabs.io" rel="noopener">ElevenLabs</a>', 'ElevenLabs')
    assert 'href="https://backupcrew.org' not in s and 'href="/"' not in s, "website link left"
    return s

# How to use (without "Get the app")
s = open(os.path.join(site, "how-to.html"), encoding="utf-8").read()
i = s.index('<h2 id="get">'); j = s.index('<h2 id="call">', i); s = s[:i] + s[j:]
s = s.replace(' <a href="#get">Get the app</a>', '')
s = common(s)
open("www/how-to.html", "w", encoding="utf-8").write(s)
used = sorted(set(re.findall(r'howto/[A-Za-z0-9/_-]+\.(?:jpg|webp|mp3|png)', s)))
if os.path.isdir("www/howto"): shutil.rmtree("www/howto")
for u in used:
    os.makedirs(os.path.dirname("www/" + u), exist_ok=True); shutil.copy(os.path.join(site, u), "www/" + u)

for page in ("privacy.html", "child-safety.html"):
    t = common(open(os.path.join(site, page), encoding="utf-8").read())
    open("www/" + page, "w", encoding="utf-8").write(t)
print("built how-to (%d files), privacy, child-safety" % len(used))
