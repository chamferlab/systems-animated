"""Build the Plan 52 drawing and inline it into animations/plan-52.html.

usage: python3 tools/build_plan52.py [source.svg] [target.html]
Pump and bearing housing come from assets/plan-23 new.svg (single seal, cooler and Plan 23 piping dropped).
The dual seal is traced from a section drawing, in its own units (shaft surface at y = 632), and is used
three times: upper and lower half in the pump, and enlarged. The rest is drawn here.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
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
src = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../assets/plan-23 new.svg'
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-52.html'
root = ET.parse(src).getroot()

def drop(parent, pred):
    for c in list(parent):
        if pred(c): parent.remove(c)
        else: drop(c, pred)

drop(root, lambda e: e.tag in (f'{{{SOD}}}namedview', f'{{{SVG}}}metadata')
     or e.get('id') in DROP_IDS or e.tag.startswith(f'{{{INK}}}'))
for e in root.iter():
    for k in list(e.attrib):
        if k.startswith(f'{{{INK}}}') or k.startswith(f'{{{SOD}}}'):
            del e.attrib[k]
    if e.get('id') in RENAME:
        e.set('id', RENAME[e.get('id')])
missing = set(RENAME.values()) - {e.get('id') for e in root.iter()}
assert not missing, missing

def add(parent, xml, first=False):
    n = ET.fromstring(f'<g xmlns="{SVG}" xmlns:xlink="{XL}">{xml}</g>')
    parent.insert(0, n) if first else parent.append(n)

# ---- piping: under the equipment, so pipe ends hide behind the casing ----
piping = root.find(".//*[@id='layer-piping']")
for c in list(piping): piping.remove(c)
add(piping, '''
  <path id="pipeDis" d="M176 440 V 116" class="pp" stroke-width="16"/>
  <path id="pipeFlush" d="M176 372 H 296 Q 312 372 312 388 V 656" class="pp" stroke-width="10"/>
  <path id="pipeHot" d="M376 656 V 470 Q 376 440 406 436 L 884 372" class="ph" stroke-width="16"/>
  <path id="pipeCold" d="M884 452 L 652 483 Q 626 487 626 513 V 974 Q 626 1000 600 1000 H 402 Q 376 1000 376 974 V 890" class="pc" stroke-width="16"/>
''')

# ---- seal chamber fluid, under the casing drawing ----
add(root.find(".//*[@id='layer-fluids']"), '''
  <rect x="186" y="694" width="94" height="49" class="pr"/><rect x="186" y="803" width="94" height="49" class="pr"/>''')

# ---- the dual seal: two contacting wet seals, face to back ----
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
vanes = ''.join(f'<path d="M{1040 + i * 24} 470 l 9 -20 h 9 l -4 20 z"/>' for i in range(11))
DUAL = f'''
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
    <g id="vanes" class="vane">{vanes}</g>
    <path d="M1532 497 H 1671 V 581 H 1653 V 569 H 1532 Z" class="col"/>
    <path d="M1561 497 H 1623 V 621 L 1608 637 L 1592 624 L 1577 637 L 1561 621 Z" class="scr"/>
    <path d="M1489 352 H 1504 V 466 H 1489 Z M1504 362 H 1546 L 1556 376 V 442 L 1546 456 H 1504 Z" class="scr"/>
    <path d="M1504 392 H 1556 M 1504 426 H 1556" stroke="#4a525a" stroke-width="3"/>
  </g>'''
defs = root.find(f'{{{SVG}}}defs')
add(defs, DUAL)
add(root.find(".//*[@id='layer-equipment']"), '''
  <g transform="translate(278 742) scale(.18) translate(-743 -632)"><use xlink:href="#dual" id="dualTop"/></g>
  <g transform="translate(278 804) scale(.18 -.18) translate(-743 -632)"><use xlink:href="#dual" id="dualBot"/></g>''')

# shaft rotation overlay, as in Plan 23
moving = root.find(f".//*[@id='layer-moving']")
i = list(moving).index(moving.find("*[@id='shaft']"))
moving.insert(i + 1, ET.fromstring(
    f'<g xmlns="{SVG}" clip-path="url(#clipShaft)">'
    '<rect id="shaftSpin" x="180" y="700" width="380" height="140" fill="url(#pSpin)"/></g>'))
defs.append(ET.fromstring(
    f'<clipPath xmlns="{SVG}" xmlns:xlink="{XL}" id="clipShaft"><use xlink:href="#shaft"/></clipPath>'))
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <pattern id="pSpinD" width="26" height="60" patternUnits="userSpaceOnUse"><path d="M0 60 L26 0" stroke="#ffffff" stroke-opacity=".4" stroke-width="6"/></pattern>
  <linearGradient id="gVes"><stop offset="0" stop-color="#8b939a"/><stop offset=".45" stop-color="#e3e7ea"/><stop offset="1" stop-color="#8b939a"/></linearGradient>
  <clipPath id="clipVes"><path d="M886 184 Q 886 158 925 156 Q 964 158 964 184 V 470 Q 964 494 925 496 Q 886 494 886 470 Z"/></clipPath>
  <clipPath id="clipDet"><rect x="665" y="606" width="860" height="314" rx="6"/></clipPath>''')

valve = lambda x, y, i, v='': (f'<g id="{i}" transform="translate({x} {y}){v}"><path d="M-14 -10 L 14 10 V -10 L -14 10 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/>'
                              '<path d="M0 0 V -17" stroke="#4f5a64" stroke-width="3"/><rect class="wheel" x="-11" y="-21" width="22" height="5" rx="2" fill="#c62f2f"/></g>')
coil = ''.join(f'<path d="M896 {393 + i * 9} Q 925 {399 + i * 9} 954 {393 + i * 9}" fill="none" stroke="#eef2f5" stroke-width="5.5"/>'
               f'<path d="M896 {393 + i * 9} Q 925 {399 + i * 9} 954 {393 + i * 9}" fill="none" stroke="#7d8890" stroke-width="1" transform="translate(0 3)"/>' for i in range(9))
switch = lambda y, i, t: (f'<path d="M848 {y} H 882" stroke="#8a9299" stroke-width="8"/><rect x="806" y="{y - 17}" width="44" height="34" rx="6" fill="#4f5a64"/>'
                          f'<circle id="{i}" cx="818" cy="{y}" r="6" fill="#3ec46d"/><text x="837" y="{y + 4}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">{t}</text>')
OVERLAY = f'''
  <g id="plan52">
    <g id="flushOrifice"><rect x="236" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="248" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="243" y="358" width="5" height="42" fill="#4f5a64"/></g>
    <g id="fittings" fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">
      <rect x="303" y="636" width="18" height="16" rx="2"/><rect x="365" y="636" width="22" height="16" rx="2"/><rect x="365" y="894" width="22" height="16" rx="2"/><path d="M301 894 H 323 V 901 H 317 V 906 H 307 V 901 H 301 Z"/>
    </g>
    <!-- reservoir -->
    <g id="cwPipes" fill="none" stroke="#2fb9e8" stroke-width="10"><path id="cwIn" d="M828 536 H 890 Q 900 536 900 526 V 470"/><path id="cwOut" d="M950 470 V 526 Q 950 536 960 536 H 1022"/></g>
    <path d="M925 490 V 552" stroke="#8a9299" stroke-width="9"/>
    <path id="pipeVent" d="M925 162 V 78 Q 925 62 941 62 H 1138" fill="none" stroke="#e9ecef" stroke-width="12"/>
    <path d="M925 118 H 878" stroke="#8a9299" stroke-width="7"/><path d="M964 200 H 1024" stroke="#8a9299" stroke-width="9"/>
    <path d="M880 184 Q 880 150 925 148 Q 970 150 970 184 V 470 Q 970 500 925 502 Q 880 500 880 470 Z" fill="url(#gVes)" stroke="#5f676e" stroke-width="2"/>
    <g clip-path="url(#clipVes)"><rect x="880" y="150" width="90" height="352" fill="#f4f7f9"/><rect id="vapour" x="880" y="150" width="90" height="352" fill="#f2b9a8" opacity="0"/>
      <rect id="liquid" x="880" y="290" width="90" height="220" class="bw"/><path id="surface" d="M880 290 H 970" stroke="#fff" stroke-width="2.5" opacity=".8"/>
      {coil}<g id="resBubbles"></g></g>
    <g id="nozzles" fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5"><rect x="864" y="361" width="18" height="22" rx="2"/><rect x="864" y="441" width="18" height="22" rx="2"/></g>
    {switch(245, 'ledH', 'LSH')}{switch(335, 'ledL', 'LSL')}
    <path d="M974 290 H 1012" stroke="#5b6875" stroke-width="1.5" stroke-dasharray="5 4"/><text x="1016" y="294" font-size="12" fill="#5b6875">normal level</text>
    <path id="levelMark" d="M974 290 l 10 -6 v 12 z" fill="#0a86c8"/>
    {valve(1000, 200, 'valveFill')}{valve(925, 530, 'valveDrain', ' rotate(90)')}{valve(1080, 62, 'valveVent')}
    <g id="ventOrifice"><rect x="1010" y="46" width="7" height="32" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="1022" y="46" width="7" height="32" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="1017" y="48" width="5" height="46" fill="#4f5a64"/></g>
    <path d="M1138 50 L 1158 62 L 1138 74 Z" id="ventArrow" fill="#aab3ba"/>
    <g id="pi"><circle cx="858" cy="112" r="22" fill="#fff" stroke="#8a9299" stroke-width="5"/><g id="piNeedle"><path d="M858 112 V 96" stroke="#1c2630" stroke-width="3.5" stroke-linecap="round"/></g><circle cx="858" cy="112" r="3" fill="#1c2630"/>
      <rect x="712" y="95" width="116" height="34" rx="4" fill="#1c2630"/><text id="roP" class="ro" x="770" y="119" text-anchor="middle">-</text></g>
    <!-- enlarged section -->
    <path d="M430 652 L 655 572 M 445 742 L 655 930" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <rect x="655" y="572" width="880" height="358" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipDet)"><g id="detail" transform="translate(690 606) scale(.57) translate(-285 -104)">
      <rect x="240" y="632" width="1560" height="190" fill="#b3b3b3"/><rect id="detSpin" x="240" y="560" width="1560" height="330" fill="url(#pSpinD)" clip-path="url(#clipShaftD)"/>
      <rect x="437" y="362" width="310" height="270" class="pr"/><rect x="295" y="624" width="150" height="8" class="pr"/>
      <path d="M743 84 Q 715 118 655 137 Q 470 190 372 240 Q 300 290 295 400 V 442 H 389 V 362 H 743 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/>
      <path d="M295 442 H 389 V 362 H 437 V 624 H 295 Z" fill="#b3b3b3" stroke="#5f676e" stroke-width="2"/>
      <use xlink:href="#dual" id="dualDet"/>
      <path d="M240 632 H 1800" stroke="#5f676e" stroke-width="2"/>
    </g></g>
    <g id="leaks"></g>
    <g id="detailCover" style="display:none"><rect x="665" y="606" width="860" height="314" rx="6" fill="#e9eef2"/><text x="1095" y="770" text-anchor="middle" font-size="19" font-weight="600" fill="#5b6875">The section is hidden during the exercise.</text></g>
    <!-- trend -->
    <g id="trend"><rect x="705" y="956" width="780" height="88" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g>
      <path id="trAl" stroke="#e2412b" stroke-width="1.5" stroke-dasharray="6 5"/><path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
add(defs, '<clipPath id="clipShaftD"><rect x="240" y="632" width="1560" height="190"/></clipPath>')

body = ''.join(ET.tostring(c, encoding='unicode') for c in root)
body = body.replace(f' xmlns="{SVG}"', '').replace(f' xmlns:xlink="{XL}"', '')
body = re.sub(r'\n\s*\n', '\n', body)
svg = ('<svg id="art" viewBox="0 0 1980 1080" xmlns="http://www.w3.org/2000/svg" '
       'xmlns:xlink="http://www.w3.org/1999/xlink" aria-label="API Plan 52 schematic">\n'
       + body + OVERLAY + '\n</svg>')

html = open(target, encoding='utf-8').read()
a, b = html.index('<!--SVG-START-->'), html.index('<!--SVG-END-->')
html = html[:a] + '<!--SVG-START-->\n' + svg + '\n' + html[b:]
open(target, 'w', encoding='utf-8').write(html)
print('ok', len(svg), 'bytes of svg')
