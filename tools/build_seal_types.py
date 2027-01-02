"""Put the parts of the QB and GSL seals into animations/seal-types.html as building blocks (var ART).

usage: python3 tools/build_seal_types.py
Takes the left half of the seal that tools/build_plan13.py inlined into plan-13.html and sorts it into
blocks: flex (ring, springs, holder), mate (fixed ring), gland, plate, bush, collar, sleeve.
Of the GSL gas seal only the seal itself is used: gflex (ring, springs, holder) and gmate (fixed ring, pins, O-rings).
Replaces everything between /*ART-START*/ and /*ART-END*/ in the page.
"""
import json, pathlib, re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent / 'animations'
s = (ROOT / 'plan-13.html').read_text(encoding='utf-8')
i = s.index('<g id="sealQB">')
seal = ET.fromstring(s[i:s.index('<g id="sealGSL">', i)].strip())
art = {}


def place(e):                                       # x and y of the first point in the drawing
    t = e.get('transform', '')
    if e.tag == 'g':
        x = float(t.split(',')[4])
        return {290: (75, 178), 295: (80, 78), 348: (82, 78)}.get(int(x), (200, 0))
    if e.tag == 'path':
        return tuple(float(v) for v in re.match(r'm (-?[\d.]+),(-?[\d.]+)', e.get('d')).groups())
    a, b = (float(e.get(k)) for k in (('x', 'y') if e.tag == 'rect' else ('cx', 'cy')))
    return (b, -a) if t.startswith('rotate') else (-b, -a)


for e in seal:
    c = e.get('class')
    if c in ('port', 'quench'):
        continue
    x, y = place(e)
    if x > 110:
        continue
    k = {'rot': 'flex', 'hold': 'flex', 'spr': 'flex', 'sta': 'mate', 'sta2': 'mate', 'gl1': 'gland', 'gl2': 'plate', 'lin': 'plate', 'bush': 'bush', 'col': 'collar', 'slv': 'sleeve'}.get(c)
    if c == 'scr':
        k = 'collar' if e.tag == 'g' and y < 90 else 'flexscr' if y > 170 else 'mate' if y > 95 else 'plate'
    if c == 'oring':
        k = {123: 'mateO', 153: 'gland'}.get(int(y)) or ('flexO' if x < 83 else 'sleeveO')
    t = ET.tostring(e, encoding='unicode')
    t = re.sub(r'stroke-width:([\d.]+)', lambda m: 'stroke-width:%.2f' % (float(m[1]) * .6), t)
    art[k] = art.get(k, '') + t
i = s.index('<g id="sealGSL">')
for e in ET.fromstring(s[i:s.index('<!--SEALS-END-->')].strip()):
    c, d, t = e.get('class'), e.get('d', ''), e.get('transform', '')
    k = {'rot': 'gflex', 'hold': 'gflex', 'spr': 'gflex', 'sta': 'gmate', 'pin': 'gmate'}.get(c)
    m = re.match(r'm (-?[\d.]+),(-?[\d.]+)', d, re.I)
    if c == 'oring' and t.startswith('rotate'):
        k = {98: None, 77: 'gmate', 75: 'gmate', 89: 'gflex', 91: 'gflex'}[int(-float(m[1]))]
    left = t.startswith('rotate') or (not t and m and float(m[1]) < 100)
    if k and left:
        art[k] = art.get(k, '') + re.sub(r'stroke-width:[\d.]+', 'stroke-width:.17', ET.tostring(e, encoding='unicode'))
assert len(art) == 13, sorted(art)
P = ROOT / 'seal-types.html'
s = P.read_text(encoding='utf-8')
a, b = '/*ART-START*/', '/*ART-END*/'
s = s[:s.index(a) + len(a)] + '\nvar ART = ' + json.dumps(art) + ';\n' + s[s.index(b):]
P.write_text(s, encoding='utf-8')
print('parts:', ', '.join(f'{k} {len(v) // 1024 + 1} kB' for k, v in art.items()))
