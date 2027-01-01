"""Shared by the build_plan*.py scripts from Plan 31 on: pump artwork, single and dual seal, valves.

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

def single_half(i, plug, extra=''):
    """half of the single seal with quench chamber and throttle bushing (Plans 62/65 and 32)"""
    return f'''
  <g id="{i}">
    <path d="M743 362 H 834 V 440 H 850 V 480 H 834 V 536 H 743 L 730 526 H 470 V 632 H 437 V 362 Z" class="pr"/>
    <path d="M834 545 V 535 H 931 V 505 H 985 V 415 H 1097 V 440 H 1250 V 536 H 1345 V 545 Z" class="qc"/>{extra}
    <path d="M766 129 H 1110 V 415 H 985 V 505 H 931 V 464 H 850 V 440 H 829 V 391 H 704 V 362 H 743 V 153 H 766 Z" class="gl1"/>
    <path d="M862 129 H 1004 V 336 H 875 L 829 391 V 421 H 770 V 391 L 862 290 Z" class="pr" opacity=".85"/>
    <path d="M862 129 V 290 L 770 391 M 829 391 L 875 336 H 1004 V 129" fill="none" stroke="#4a525a" stroke-width="3" stroke-dasharray="12 8"/>
    <path d="M1134 129 H 1345 V 500 H 1250 V 440 H 1097 V 415 H 1110 V 153 H 1134 Z" class="gl2"/>
    <rect x="1178" y="129" width="60" height="313" class="{'qp' if plug == 'pl62' else 'qd'}"/><path d="M1178 129 V 440 M 1238 129 V 440" stroke="#4a525a" stroke-width="3"/>
    <path d="M1178 118 H 1238 V 215 H 1178 Z" class="plug {plug}"/>
    <path d="M1256 500 H 1339 V 538 H 1256 Z" class="bush"/>
    <rect x="850" y="468" width="81" height="68" class="sta"/><rect x="834" y="480" width="17" height="56" class="sta"/>
    <ellipse cx="883" cy="479" rx="17" ry="13" class="oring"/><ellipse cx="753" cy="331" rx="11" ry="16" class="oring"/><ellipse cx="1122" cy="336" rx="11" ry="16" class="oring"/>
    <path d="M470 526 H 730 L 743 545 H 1500 V 632 H 470 Z" class="slv"/>
    <rect x="529" y="592" width="58" height="40" class="pr"/><circle cx="558" cy="611" r="20" class="oring"/>
    {flexible(0, 0, RING)}
    <path d="M1392 470 H 1512 V 632 H 1500 V 545 H 1392 Z" class="col"/>
    <path d="M1421 470 H 1483 V 621 L 1468 637 L 1452 624 L 1437 637 L 1421 621 Z" class="scr"/>
    <path d="M1345 300 H 1358 V 400 H 1345 Z M1358 310 H 1392 L 1402 322 V 380 L 1392 392 H 1358 Z" class="scr"/>
  </g>'''

def dual_seal(vanes=True):
    """two contacting wet seals, face to back (Plans 52 and 54); the vanes are the pumping ring"""
    v = ''.join(f'<path d="M{1040 + i * 24} 470 l 9 -20 h 9 l -4 20 z"/>' for i in range(11)) if vanes else ''
    return f'''
  <g id="dual">
    <path d="M743 362 H 834 V 440 H 850 V 480 H 834 V 536 H 743 L 730 526 H 470 V 632 H 437 V 362 Z" class="pr"/>
    <path d="M743 545 V 535 H 931 V 505 H 985 V 415 H 1110 V 427 H 1217 V 129 H 1359 V 490 H 1375 V 506 H 1359 V 556 H 1257 V 569 H 1246 L 1246 545 Z" class="bu"/>
    <path d="M1257 556 H 1359 V 552 H 1532 V 569 H 1257 Z" fill="#fff"/>
    <path d="M766 129 H 1110 V 415 H 985 V 505 H 931 V 464 H 850 V 440 H 829 V 391 H 704 V 362 H 743 V 153 H 766 Z" class="gl1"/>
    <path d="M862 129 H 1004 V 336 H 875 L 829 391 V 421 H 770 V 391 L 862 290 Z" class="pr" opacity=".85"/>
    <path d="M862 129 V 290 L 770 391 M 829 391 L 875 336 H 1004 V 129" fill="none" stroke="#4a525a" stroke-width="3" stroke-dasharray="12 8"/>
    <path d="M1134 129 H 1489 V 552 H 1470 V 529 H 1456 V 490 H 1359 V 427 H 1097 V 415 H 1110 V 153 H 1134 Z" class="gl2"/>
    <rect x="1217" y="129" width="142" height="299" class="bu"/>
    <path d="M1217 129 V 427 M 1359 129 V 427" stroke="#4a525a" stroke-width="3" fill="none"/>
    <rect x="850" y="468" width="81" height="68" class="sta"/><rect x="834" y="480" width="17" height="56" class="sta"/>
    <rect x="1375" y="494" width="81" height="68" class="sta"/><rect x="1359" y="506" width="17" height="56" class="sta"/>
    <ellipse cx="883" cy="479" rx="17" ry="13" class="oring"/><ellipse cx="1408" cy="504" rx="17" ry="13" class="oring"/>
    <ellipse cx="753" cy="331" rx="11" ry="16" class="oring"/><ellipse cx="1122" cy="336" rx="11" ry="16" class="oring"/>
    <path d="M470 526 H 730 L 743 545 H 1246 L 1257 569 H 1653 V 632 H 470 Z" class="slv"/>
    <rect x="529" y="592" width="58" height="40" class="pr"/><circle cx="558" cy="611" r="20" class="oring"/>
    {flexible(0, 0, RING)}
    {flexible(525, 18, RING)}
    <g id="vanes" class="vane">{v}</g>
    <path d="M1532 497 H 1671 V 581 H 1653 V 569 H 1532 Z" class="col"/>
    <path d="M1561 497 H 1623 V 621 L 1608 637 L 1592 624 L 1577 637 L 1561 621 Z" class="scr"/>
    <path d="M1489 352 H 1504 V 466 H 1489 Z M1504 362 H 1546 L 1556 376 V 442 L 1546 456 H 1504 Z" class="scr"/>
    <path d="M1504 392 H 1556 M 1504 426 H 1556" stroke="#4a525a" stroke-width="3"/>
  </g>'''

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
