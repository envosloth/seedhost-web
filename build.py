"""Builds the site two ways.

1. Standalone previews next to the sources (index.html, download.html): every asset embedded,
   so they open straight from disk.
2. dist/: the version that goes on https://seedhost.org. Assets are separate files with a
   content hash in the name (cached for a year), pages use clean URLs (/download), and the
   folder carries .htaccess, robots.txt, sitemap.xml, favicon.ico and a 404 page.
"""
from pathlib import Path
from datetime import date
import base64, hashlib, io, re, shutil
from PIL import Image

root = Path(__file__).resolve().parent
SITE = 'https://seedhost.org'
MIME = {'.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2', '.mp4': 'video/mp4'}
TEXT = {'.css', '.svg'}
ASSET = r'@@([a-z0-9.-]+\.(?:webp|png|woff2|mp4))@@'
PAGES = [('home.html', 'index.html', '/'), ('get.html', 'download.html', '/download')]


def include(match):
    p = root / match[1]
    return p.read_text(encoding='utf8') if p.suffix in TEXT else match[0]


def check(name, page):
    assert '@@' not in page, (name, re.findall(r'@@[^@]{0,40}@@', page)[:3])


# ---------- 1. Standalone previews ----------
licence = (root / 'OFL.txt').read_text(encoding='utf8').replace('--', '—')
embed = lambda m: 'data:' + MIME[(root / m[1]).suffix] + ';base64,' + base64.b64encode((root / m[1]).read_bytes()).decode()
for source, target, _ in PAGES:
    page = re.sub(r'@@([a-z0-9.-]+)@@', include, (root / source).read_text(encoding='utf8'))
    page = re.sub(ASSET, embed, page).replace('@@LICENSE@@', licence)
    check(source, page)
    (root / target).write_text(page, encoding='utf8')
    print('Standalone', target, (root / target).stat().st_size, 'bytes')

# ---------- 2. Hosted build ----------
dist = root / 'dist'
shutil.rmtree(dist, ignore_errors=True)
(dist / 'assets').mkdir(parents=True)
published = {}


def publish(name, data=None):
    """Copy an asset into dist/assets under a content-hashed name; return its URL path."""
    if name not in published:
        data = (root / name).read_bytes() if data is None else data
        stem, ext = name.rsplit('.', 1)
        url = f'/assets/{stem}.{hashlib.sha256(data).hexdigest()[:10]}.{ext}'
        (dist / url[1:]).write_bytes(data)
        published[name] = url
    return published[name]


def smaller_webp(name):
    """Lossless WebP copy of a PNG when it is smaller (the hero landscape)."""
    buf = io.BytesIO()
    Image.open(root / name).save(buf, 'WEBP', lossless=True, method=6)
    return buf.getvalue() if buf.tell() < (root / name).stat().st_size else None


hollow = smaller_webp('hollow.png')


def link(m):
    name = m[1]
    if name == 'hollow.png' and hollow:
        return publish('hollow.webp', hollow)
    return publish(name)


og = publish('og.png')
font = publish('manrope.woff2')
notice = f'<!-- Manrope font: SIL Open Font License 1.1, {publish("OFL.txt")} -->'
for source, target, path in PAGES + [('missing.html', '404.html', None)]:
    page = re.sub(r'@@([a-z0-9.-]+)@@', include, (root / source).read_text(encoding='utf8'))
    page = re.sub(ASSET, link, page).replace('<!-- Manrope license: @@LICENSE@@ -->', notice)
    page = (page.replace('href="download.html"', 'href="/download"')
                .replace('href="index.html#', 'href="/#').replace('href="index.html"', 'href="/"'))
    head = f'<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>'
    if path:
        title = re.search(r'property="og:title" content="([^"]+)"', page)[1]
        head += (f'<link rel="canonical" href="{SITE}{path}">'
                 f'<meta property="og:url" content="{SITE}{path}"><meta property="og:site_name" content="SeedHost">'
                 f'<meta property="og:image" content="{SITE}{og}"><meta property="og:image:width" content="1200">'
                 f'<meta property="og:image:height" content="630"><meta property="og:image:alt" content="{title}">'
                 f'<meta name="twitter:card" content="summary_large_image">')
    page = page.replace('<link rel="icon"', head + '<link rel="icon"', 1)
    check(source, page)
    assert 'data:' not in page and 'index.html' not in page and 'download.html' not in page, source
    (dist / target).write_text(page, encoding='utf8')

# Browsers ask for /favicon.ico on their own; answer with the seed instead of the 404 page.
Image.open(root / 'seed.png').save(dist / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
(dist / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf8')
today = date.today().isoformat()
(dist / 'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n' for _, _, p in PAGES)
    + '</urlset>\n', encoding='utf8')
shutil.copy(root / 'htaccess.txt', dist / '.htaccess')

total = 0
for f in sorted(dist.rglob('*')):
    if f.is_file():
        total += f.stat().st_size
        print(f'  {f.relative_to(dist).as_posix():40} {f.stat().st_size:>10,}')
print('Hosted build dist/', f'{total:,}', 'bytes')
