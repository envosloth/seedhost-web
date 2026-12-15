"""Check the hosted output, not just the homepage template."""
from pathlib import Path
import re, hashlib
from PIL import Image
root = Path(__file__).resolve().parents[1]
site = root/'dist'
icon = (root/'seed.png').read_bytes()
assert hashlib.sha1(b'blob %d\0'%len(icon)+icon).hexdigest()=='48907155e5698ddc4bcfcade3939aa8f1778745c', 'Use the desktop 1.0 icon'
assert (site/'favicon.ico').read_bytes()==(root/'seed.ico').read_bytes()
asset = next((site/'assets').glob('seed.*.png'))
assert asset.read_bytes()==icon
for page in site.rglob('*.html'):
    html = page.read_text(encoding='utf8')
    assert asset.name in html and 'seed-wordmark' in html, page
    assert re.findall(r'<link rel="icon"[^>]*href="([^"]+)"', html) == ['/favicon.png'], page
    assert re.findall(r'<link rel="apple-touch-icon"[^>]*href="([^"]+)"', html) == ['/apple-touch-icon.png'], page
    visible = re.sub('<script.*?</script>|<[^>]+>','',html,flags=re.S)
    assert not re.search(r'\bSeedHost\b(?!\.exe|-[0-9]|/)',visible), page
assert (site/'favicon.png').read_bytes() == icon
assert '"logo":"https://seedhost.org/favicon.png"' in (site/'index.html').read_text(encoding='utf8')
with Image.open(site/'apple-touch-icon.png') as touch, Image.open(root/'seed.png') as app:
    assert touch.size == (180, 180) and touch.tobytes() == app.resize(touch.size, Image.Resampling.NEAREST).tobytes()
art = re.search(r'\.art\{background:[^}]+', (site/'index.html').read_text(encoding='utf8'))
assert art and 'image-rendering:pixelated' in art[0]
print('Desktop icon, favicon, wordmark, page names and pixel rendering OK')