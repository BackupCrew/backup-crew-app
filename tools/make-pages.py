# Builds the app's own copies of the website pages so the app never opens backupcrew.org:
#   www/how-to.html (+ www/howto/), www/privacy.html, www/child-safety.html
# Run from the app repo:  python3 tools/make-pages.py ../backupcrew-website
import sys, os, re, shutil
site = sys.argv[1] if len(sys.argv) > 1 else "../backupcrew-website"

def common(s):
    # these pages open inside the app (in the "page" view, under the app's own tab bar),
    # so they have no Home/Back bar of their own
    s = re.sub(r'<style>\.homebar\{.*?</style>\s*', '', s, flags=re.S)
    s = re.sub(r'<nav class="homebar".*?</nav>\s*', '', s, flags=re.S)
    s = re.sub(r'<style>\.sitetabs\{.*?</style>\s*', '', s, flags=re.S)
    s = re.sub(r'<nav class="sitetabs".*?</nav>\s*', '', s, flags=re.S)
    # the website's floating Top button (the app page scrolls inside the app instead)
    s = re.sub(r'<style>\.totop\{.*?</style>\s*<button type="button" class="totop".*?</button>\s*<script>.*?</script>\s*', '', s, flags=re.S)
    # the app has its own Night ops switch; the page still follows it
    s = re.sub(r'<div class="nightrow">.*?</div>\s*<script>.*?</script>\s*', '', s, count=1, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{var b=document\.getElementById\("nightbtn"\).*?</script>\s*', '', s, count=1, flags=re.S)
    s = re.sub(r'(main\{max-width:\d+px;margin:0 auto;padding:)32px 20px 64px\}', r'\g<1>4px 4px 24px}', s)
    # links between the bundled pages stay inside the app
    for page in ("privacy.html", "child-safety.html", "how-to.html"):
        s = s.replace('href="https://backupcrew.org/%s"' % page, 'href="%s"' % page)
    s = s.replace('<a href="https://backupcrew.org">backupcrew.org</a>', 'backupcrew.org')
    s = s.replace('<a href="https://elevenlabs.io" rel="noopener">ElevenLabs</a>', 'ElevenLabs')
    assert 'href="https://backupcrew.org' not in s and 'href="/"' not in s and 'class="homebar"' not in s and 'class="sitetabs"' not in s and 'id="nightbtn"' not in s and 'getElementById("nightbtn")' not in s and 'id="totop"' not in s, "website link or bar left"
    return s

# How to use (without "Get the app")
s = open(os.path.join(site, "how-to.html"), encoding="utf-8").read()
i = s.index('<h2 id="get">'); j = s.index('<h2 id="call">', i); s = s[:i] + s[j:]
s = s.replace(' <a href="#get">Get the app</a>', '')
s = s.replace('var AUTOSTART = true;', 'var AUTOSTART = false;')
# in the app the phone picture stays small so the Play / Next buttons fit on screen
assert '.phone{width:210px}' in s   # in the app: wait for Play, then voice on
assert 'var AUTOSTART = false;' in s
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
