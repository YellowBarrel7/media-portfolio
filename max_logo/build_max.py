# Builds a Max_Media_Studies_portfolio<N>.html from v4 + the Final Project page sources in this folder
# (final_page_body.html, final_page_extra.css, images in max_final_media/).
#   python build_max.py                      -> writes Max_Media_Studies_portfolio7.html
#   python build_max.py path\to\out.html     -> writes there instead (used to test the build)
# Same steps as build_max_v5.py; images can be .png or .jpg, and {img:name} may also point at max_final_media/moodboards/.
import base64, io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'Max_Media_Studies_portfolio4.html')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'Max_Media_Studies_portfolio7.html')
MEDIA = os.path.join(ROOT, 'max_final_media')

def jpeg_uri(path, width=1100, q=84):
    im = Image.open(path).convert('RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

imgs = {}
for folder in (MEDIA, os.path.join(MEDIA, 'moodboards')):
    if os.path.isdir(folder):
        for f in os.listdir(folder):
            if f.lower().endswith(('.png', '.jpg', '.jpeg')):
                imgs.setdefault(os.path.splitext(f)[0], os.path.join(folder, f))
imgs['mm_logo_polished'] = os.path.join(HERE, 'mm_logo.png')
WIDE = {'mm_logo_polished': 1600, 'mm_ident3d_poster': 1280, 'halloween_house': 1400, 'shining_aerial': 1400, 'shining_lake': 1400}

body = open(os.path.join(HERE, 'final_page_body.html'), encoding='utf-8').read()
# {include:file.html} pulls in a generated snippet (e.g. the storyboard)
body = re.sub(r'\{include:([\w.]+)\}', lambda m: open(os.path.join(HERE, m.group(1)), encoding='utf-8').read().strip(), body)
def img_sub(m):
    name = m.group(1)
    if name.startswith('mb_'):
        return jpeg_uri(imgs[name], 820, 78)
    return jpeg_uri(imgs[name], WIDE.get(name, 1100))
body = re.sub(r'\{img:(\w+)\}', img_sub, body)
vid = 'data:video/mp4;base64,' + base64.b64encode(open(os.path.join(HERE, 'mm_logo_ident_3d_web.mp4'), 'rb').read()).decode()
body = body.replace('{vid:ident}', vid)
assert '{img:' not in body and '{vid:' not in body

css = open(os.path.join(HERE, 'final_page_extra.css'), encoding='utf-8').read()
v6css = os.path.join(HERE, 'final_page_extra_v6.css')
if os.path.exists(v6css) and len(sys.argv) < 3:   # pass a 2nd arg to leave it out (rebuilds v5 exactly)
    css += open(v6css, encoding='utf-8').read()
js = """
<script>
  // the logo ident is stored inside the page: turn it into a playable file, click toggles sound
  document.querySelectorAll('video[data-inline]').forEach(function (v) {
    fetch(v.getAttribute('data-inline')).then(function (r) { return r.blob(); }).then(function (b) {
      v.src = URL.createObjectURL(b); v.play().catch(function () {});
    });
    v.addEventListener('click', function () { v.muted = !v.muted; if (!v.muted) { v.currentTime = 0; v.play(); } });
  });
<\\/script>
"""

s = open(SRC, encoding='utf-8').read()
start = s.index('<script type="text/plain" id="mm-page-final">')
end = s.index('</html>\n</script>', start)
page = s[start:end]

i = page.rindex('</style>')
page = page[:i] + css + page[i:]
a = page.index('<header class="hero">')
b = page.index('</main>\n</div>', a) + len('</main>\n</div>')
page = page[:a] + body.strip() + js + page[b:]
assert '</script>' not in page.replace('<\\/script>', ''), 'unescaped </script> inside the page block'

s = s[:start] + page + s[end:]

# Every page runs inside a srcdoc iframe, where a plain "#section" link resolves against the
# Squarespace page's URL and loads that page into the frame (the portfolio vanishes). This makes
# in-page links scroll instead, on all three pages. Links with onclick (mmGo page switches) are left alone.
ANCHOR_FIX = """<script>
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
  if (!a || a.hasAttribute('onclick')) return;
  e.preventDefault();
  var id = decodeURIComponent(a.getAttribute('href').slice(1));
  var t = id && document.getElementById(id);
  if (!t) { window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
  t.scrollIntoView({ behavior: 'smooth', block: 'start' });
  // pictures loading on the way can push the section down: correct once the scroll has settled
  setTimeout(function () {
    var off = t.getBoundingClientRect().top - (parseFloat(getComputedStyle(t).scrollMarginTop) || 0);
    if (Math.abs(off) > 40) t.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, 1100);
}, true);
</script>"""
import html as _html
a_ = s.index('<iframe'); b_ = s.index('></iframe>', a_)
main = s[a_:b_]
assert main.count('&lt;/body&gt;') == 1
main = main.replace('&lt;/body&gt;', _html.escape(ANCHOR_FIX, quote=True) + '&lt;/body&gt;')
s = s[:a_] + main + s[b_:]
for pid in ('prelim', 'final'):
    st = s.index(f'<script type="text/plain" id="mm-page-{pid}">')
    en = s.index('</html>\n</script>', st)
    blk = s[st:en]
    assert blk.count('</body>') == 1, pid
    blk = blk.replace('</body>', ANCHOR_FIX.replace('</script>', '<\\/script>') + '\n</body>')
    s = s[:st] + blk + s[en:]
s = s.replace('<title>Final Project — Maximilian Matuzani</title>', '<title>Spectrophobia — Final Project — Maximilian Matuzani</title>')
open(OUT, 'w', encoding='utf-8').write(s)
print(OUT, round(os.path.getsize(OUT) / 1e6, 2), 'MB')
