"""Build: src.html + beágyazott képek -> index.html + ekonyv-osszefoglalo.html.

Használat a repo gyökeréből:  python3 build.py
Az útvonalak a script helyéhez képest relatívak (korábban a
'/workspace/ekonyv/...' abszolút útvonal volt beégetve, ami sehol
nem létezett, ezért a build FileNotFoundError-rel elhasalt).
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent
s = (ROOT / 'src.html').read_text(encoding='utf-8')
for k, f in [('HERO', 'hero'), ('LOGO', 'logo'), ('UPLOAD', 'upload'), ('SPOILER', 'spoiler')]:
    b = base64.b64encode((ROOT / 'assets' / f'{f}.webp').read_bytes()).decode()
    s = s.replace('{{' + k + '}}', 'data:image/webp;base64,' + b)
assert '{{' not in s, 'Maradt behelyettesítetlen {{...}} minta a kimenetben!'
for out in ('ekonyv-osszefoglalo.html', 'index.html'):
    (ROOT / out).write_text(s, encoding='utf-8')
print(len(s.encode()))
