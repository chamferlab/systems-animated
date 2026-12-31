"""Shared by build_plan52.py, build_plan72.py, build_plan74.py and build_plan31.py: pump artwork, parts of the dual seal, valves.

Pump and bearing housing come from assets/plan-23 new.svg. The single seal, cooler and Plan 23 piping are dropped.
"""
import os, re, sys
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
XL = 'http://www.w3.org/1999/xlink'
INK = 'http://www.inkscape.org/namespaces/inkscape'
SOD = 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XL)

RENAME = {'path1992': 'product', 'path9209': 'shaft'}
# Plan 23 only: cooler, gauges, readouts, valves, seal chamber fluid
DROP_IDS = {'circle3', 'rect3', 'g60', 'rect4', 'valve-example-lever', 'valve-example-pivot',
            'rect269', 'readout-example', 'circle56', 'rect56', 'g61', 'rect58', 'g59', 'circle59', 'layer-guides',
            'g267', 'layer7', 'path269', 'path270'}
# the single seal
DROP_IDS |= set("""
path8409 path8398 path7879 path7883 path7885 path7896 path7977 circle7979 path7981 path7983 path7987 path7989
path7991 path7993 path7999 path8001 rect8440 path8003 path8076 path8078 path8080 path8082 path8084 path8103
path8105 path8107 path8109 path8129 path7913 path7915 path7917 path7919 path7921 path7923 path7925 path7927
path7929 path7931 path7933 path7935 path7937 path7939 path7941 path7943 path7945 path7947 path7949 path7951
path7953 path7955 path7957 path7959 path7961 path7963 path7965 path7967 path7969 path7971 path7973 path8131
path8133 path8135 path8138 path8141 path8144 path8146 path7889 path8400 path8405 path8407 path8411 path8413
path8432 rect8434 path7891 rect8436 rect8615 rect8617 circle8633 path38 path39 path40 path41 path42 path43
path44 circle44 path45 path46 path47 path48 path49 path50 path51 path52 path53 path54 path60 path61 path62
path63 path64 path65 path66 path67 path68 path69 path70 path71 path72 path73 path74 path75 path76 path77
path78 path79 path80 path81 path82 path83 path84 path85 path86 path87 path88 path89 path90 path91 path92
path93 path94 path95 path96 path97 path98 path99 path100 path101 path102 path103 path104 path105 path106
path107 path108 path109 path110 path111 path112 path113 path114 path115 path116 path117 path118 path119
rect149 rect150 circle150
""".split())

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = HERE + '/../assets/plan-23 new.svg'

def drop(parent, pred):
    for c in list(parent):
        if pred(c): parent.remove(c)
        else: drop(c, pred)

def add(parent, xml, first=False):
    n = ET.fromstring(f'<g xmlns="{SVG}" xmlns:xlink="{XL}">{xml}</g>')
    parent.insert(0, n) if first else parent.append(n)

def load_pump(src=SRC, rename=RENAME, drop_ids=DROP_IDS):
    root = ET.parse(src).getroot()
    drop(root, lambda e: e.tag in (f'{{{SOD}}}namedview', f'{{{SVG}}}metadata')
         or e.get('id') in drop_ids or e.tag.startswith(f'{{{INK}}}'))
    for e in root.iter():
        for k in list(e.attrib):
            if k.startswith(f'{{{INK}}}') or k.startswith(f'{{{SOD}}}'):
                del e.attrib[k]
        if e.get('id') in rename:
            e.set('id', rename[e.get('id')])
    missing = set(rename.values()) - {e.get('id') for e in root.iter()}
    assert not missing, missing
    return root

def spring(x, y):
    n, w, h = 9, 141, 36
    d = ''.join(f'M{x + i * w / n + 9:.1f} {y} L {x + i * w / n + 3:.1f} {y + h} ' for i in range(n))
    b = ''.join(f'M{x + i * w / n + 3:.1f} {y + h} L {x + (i + 1) * w / n + 9:.1f} {y} ' for i in range(n - 1))
    return f'<path d="{b}" stroke="#66727e" stroke-width="3" fill="none"/><path d="{d}" stroke="#2f3b46" stroke-width="6.5" stroke-linecap="round" fill="none"/>'

def flexible(dx, dy, ring):
    """spring holder, springs, thrust ring, turning ring and O-ring of one seal"""
    p = ' '.join(f'{x + dx},{y + dy}' for x, y in ring)
    r = lambda x, y, w, h: f'<rect x="{x + dx}" y="{y + dy}" width="{w}" height="{h}"'
    return (r(510, 453, 267, 11) + ' class="hold"/>' + r(486, 453, 24, 73) + ' class="hold"/>' + r(486, 515, 95, 11) + ' class="hold"/>'
            + spring(499 + dx, 471 + dy) + r(638, 465, 12, 58) + ' class="hold"/>'
            + f'<polygon points="{p}" class="rot"/>'
            + f'<circle cx="{667 + dx}" cy="{513 + dy}" r="13" class="oring"/>')

RING = [(672, 466), (818, 466), (818, 491), (833, 491), (833, 535), (819, 535), (819, 541), (782, 541), (782, 523), (681, 523),
        (681, 500), (650, 500), (650, 478), (672, 478)]

valve = lambda x, y, i, v='': (f'<g id="{i}" transform="translate({x} {y}){v}"><path d="M-14 -10 L 14 10 V -10 L -14 10 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/>'
                              '<path d="M0 0 V -17" stroke="#4f5a64" stroke-width="3"/><rect class="wheel" x="-11" y="-21" width="22" height="5" rx="2" fill="#c62f2f"/></g>')

def spin_shaft(root, defs):
    """shaft rotation overlay, as in Plan 23"""
    moving = root.find(f".//*[@id='layer-moving']")
    i = list(moving).index(moving.find("*[@id='shaft']"))
    moving.insert(i + 1, ET.fromstring(
        f'<g xmlns="{SVG}" clip-path="url(#clipShaft)">'
        '<rect id="shaftSpin" x="180" y="700" width="380" height="140" fill="url(#pSpin)"/></g>'))
    defs.append(ET.fromstring(
        f'<clipPath xmlns="{SVG}" xmlns:xlink="{XL}" id="clipShaft"><use xlink:href="#shaft"/></clipPath>'))

def write_page(root, overlay, target, label):
    body = ''.join(ET.tostring(c, encoding='unicode') for c in root)
    body = body.replace(f' xmlns="{SVG}"', '').replace(f' xmlns:xlink="{XL}"', '')
    body = re.sub(r'\n\s*\n', '\n', body)
    svg = ('<svg id="art" viewBox="0 0 1980 1080" xmlns="http://www.w3.org/2000/svg" '
           'xmlns:xlink="http://www.w3.org/1999/xlink" aria-label="' + label + '">\n'
           + body + overlay + '\n</svg>')

    html = open(target, encoding='utf-8').read()
    a, b = html.index('<!--SVG-START-->'), html.index('<!--SVG-END-->')
    html = html[:a] + '<!--SVG-START-->\n' + svg + '\n' + html[b:]
    open(target, 'w', encoding='utf-8').write(html)
    print('ok', len(svg), 'bytes of svg')
