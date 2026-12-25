"""Pack the website into dist/seal-animations-<date>.zip for offline use.

usage: python3 tools/make_dist.py
The zip holds only what the site needs (no originals, tools or drawing sources).
Unzip it anywhere and open index.html in a browser.
"""
import datetime, json, pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOP = 'seal-animations'
README = """SEAL SYSTEM ANIMATIONS - OFFLINE COPY ({date})

1. Extract the whole zip first (right-click > Extract All). Don't open it from inside the zip.
2. Open the folder "{top}" and double-click index.html.

It runs in Edge, Chrome or Firefox. No internet connection or installation is needed.
Keep all files and folders together.
"""

catalog = json.loads(re.search(r'/\*CATALOG-START\*/(.*)/\*CATALOG-END\*/',
                               (ROOT / 'assets/catalog.js').read_text(encoding='utf-8'), re.S).group(1))
files = [ROOT / 'index.html', ROOT / 'view.html']
files += [p for p in sorted((ROOT / 'assets').rglob('*')) if p.is_file() and not p.name.startswith('plan-')]
for a in catalog:
    files += [ROOT / 'animations' / (a['id'] + '.html'), ROOT / 'thumbs' / (a['id'] + '.png')]
missing = [str(p) for p in files if not p.is_file()]
assert not missing, missing

date = datetime.date.today().isoformat()
out = ROOT / 'dist' / f'{TOP}-{date}.zip'
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.writestr(f'{TOP}/README.txt', README.format(date=date, top=TOP).replace('\n', '\r\n'))
    for p in files:
        z.write(p, f'{TOP}/{p.relative_to(ROOT).as_posix()}')
print(f'{out.relative_to(ROOT)}  {len(catalog)} animations, {len(files) + 1} files, {out.stat().st_size / 1e6:.1f} MB')
