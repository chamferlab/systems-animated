"""Inline the two seal drawings into animations/plan-13.html, in the colours of the other piping plans.

usage: python3 tools/build_plan13.py [QB.svg] [GSL.svg]
Default source folder is ppt_courses/ (kept out of git). Parts are found by their Inkscape ids:
if a drawing is made again and the ids change, update PARTS.
Replaces everything between <!--SEALS-START--> and <!--SEALS-END--> in the page.
"""
import pathlib, re, sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / 'animations/plan-13.html'
SRC = [pathlib.Path(a) for a in sys.argv[1:3]] or [ROOT / 'ppt_courses/QB.svg', ROOT / 'ppt_courses/GSL.svg']
SKIP = ''
# class -> ids. SKIP: casing and shaft, drawn by the page. 'port' and 'quench' become groups of their own.
PARTS = {
    'QB': {
        SKIP: 'rect3389 rect4209 rect3020',
        'gl1': 'path1 path4207', 'gl2': 'rect3423 rect4227', 'bush': 'path3395 path4215',
        'scr': 'path3429 path3431 path3433 path4233 path4235 path4237 path3417 path4221 rect3409 rect4217 g3465 g4313 g3491 g4353',
        'sta': 'path3391 path4211', 'sta2': 'path3393 path4213', 'rot': 'path3397 path4253',
        'hold': 'rect3399 rect3401 rect3403 rect3407 path3405 rect4255 rect4257 rect4261 rect4263 path4283',
        'slv': 'path3413 path4317', 'col': 'rect3383 g4000 rect4315 g4323',
        'oring': 'circle3515 circle4249 circle4251 circle3517 ellipse3519 circle4357 ellipse4365 ellipse1',
        'port': 'path3493 path3495 rect3497 path3421', 'quench': 'path4809 path4803 rect4805 path4801',
        'lin': 'path3425 path3427 path4229 path4231',
    },
    'GSL': {
        SKIP: 'rect3389 rect4209 rect3020',
        'gl1': 'path10575 path10682', 'gl2': 'path10587 path10694',
        'scr': 'path10591 path10593 path10595 path10597 path10696 path10698 path10700 path10702 rect4217 rect7 g4313 g20',
        'pin': 'rect10577 path10579 rect10581 rect10684 path10686 rect10688',
        'sta': 'path10543 path10643', 'rot': 'path10583 path10690', 'hold': 'path10571 path10678 path10724 path10738',
        'slv': 'path10722', 'col': 'path10726 path10740',
        'oring': 'path10611 path10613 path10615 path10617 path10710 path10712 path10714 path10716 path10732 path10746',
        'port': 'path3493 path3495 rect3497 path3421',
    },
}
GEOM = ('d', 'x', 'y', 'width', 'height', 'cx', 'cy', 'r', 'rx', 'ry')


def num(s):
    return re.sub(r'-?\d+\.\d{3,}(?!\d*e)', lambda m: f'{float(m[0]):.3f}'.rstrip('0').rstrip('.'), s)


def scale(t):
    m = re.match(r'matrix\(([^)]*)\)', t or '')
    if not m:
        return 1
    a, b, c, d = [float(v) for v in re.split(r'[ ,]+', m[1])[:4]]
    return abs(a * d - b * c) ** .5


def shape(e, k, cls=''):
    tag = e.tag.split('}')[-1]
    t = f' transform="{e.get("transform")}"' if e.get('transform') else ''
    k *= scale(e.get('transform'))
    if tag == 'g':
        return f'<g{t}{cls}>' + ''.join(shape(c, k) for c in e) + '</g>'
    at = ''.join(f' {a}="{num(" ".join(e.get(a).split()))}"' for a in GEOM if e.get(a))
    w = f' style="stroke-width:{(.25 if k < .5 else .45) / k:.2f}"'
    return f'<{tag}{t}{cls}{w}{at}/>'


out = []
for path, (name, parts) in zip(SRC, PARTS.items()):
    layer = [e for e in ET.parse(path).getroot() if e.tag.endswith('}g')][0]
    kind = {i: c for c, ids in parts.items() for i in ids.split()}
    missing = set(kind) - {e.get('id') for e in layer.iter()}
    assert not missing, (name, missing)
    body, side = [], {'port': [], 'quench': []}
    for e in layer:
        c = kind.get(e.get('id'), 'spr')            # everything not listed is a spring
        if c == SKIP:
            continue
        if c in side:
            side[c].append(shape(e, 1, ' class="thr"' if 'dasharray:0.' in (e.get('style') or '') or e.get('id') in ('path3421', 'path4801') else ''))
        else:
            body.append(shape(e, 1, f' class="{c}"'))
    out.append(f'<g id="seal{name}">' + ''.join(body) + ''.join(f'<g class="{k}">' + ''.join(v) + '</g>' for k, v in side.items() if v) + '</g>')

s = PAGE.read_text(encoding='utf-8')
a, b = '<!--SEALS-START-->', '<!--SEALS-END-->'
assert a in s and b in s
s = s[:s.index(a) + len(a)] + '\n' + '\n'.join(out) + '\n' + s[s.index(b):]
PAGE.write_text(s, encoding='utf-8')
print('seals inlined,', sum(map(len, out)) // 1024, 'kB')
