"""Pack the static site into one HTML file using Python 3."""
from pathlib import Path
import base64
import mimetypes
import re

root = Path(__file__).resolve().parent

def inline(name):
    data = (root / 'assets' / name).read_bytes()
    mime = mimetypes.guess_type(name)[0] or 'image/webp'
    return 'data:' + mime + ';base64,' + base64.b64encode(data).decode('ascii')

page = (root / 'index.html').read_text(encoding='utf8')
photos = (root / 'photos.js').read_text(encoding='utf8')
keys = set(re.findall(r"^\s*(\w+):\s*\{file:", photos, re.M))
def remove_fallback(match):
    return match[1] if match[2] in keys else match[0]
page = re.sub(r'(<img data-photo="(\w+)") src="[^"]+"', remove_fallback, page)
page = re.sub(r'assets/([\w.-]+\.(?:webp|ttf|jpeg|jpg|png))', lambda m: inline(m[1]), page)
photos = re.sub(r"file:'([^']+)'", lambda m: "file:'" + inline(m[1]) + "'", photos)
page = page.replace("img.src='assets/'+item.file", "img.src=item.file")
page = page.replace('<script src="photos.js"></script>', '<script>'+photos+'</script>')
for license_file in ['OFL.txt', 'Prata-license.txt']:
    page += '\n<!--' + (root / license_file).read_text(encoding='utf8') + '-->'
(root.parent / 'Brulee-Orbit.html').write_text(page, encoding='utf8')
