"""Clean the Inkscape drawing and inline it into animations/plan-23.html.

usage: python3 tools/build_plan23.py [source.svg] [target.html]
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import re, sys
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
XL = 'http://www.w3.org/1999/xlink'
INK = 'http://www.inkscape.org/namespaces/inkscape'
SOD = 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XL)

# Inkscape auto-id  ->  id the animation code uses
RENAME = {
    'path211': 'pipeHot', 'path150': 'pipeHot2',
    'path210': 'pipeCold', 'path151': 'pipeCold2',
    'path269': 'chamberTop', 'path270': 'chamberBot', 'path1992': 'product',
    'path20356': 'shellWater', 'path9209': 'shaft',
    'needle-example': 'needleHot', 'g57': 'needleCold',
    'valve-example-lever': 'ventLever', 'valve-example-pivot': 'ventPivot',
    'g59': 'drainLever', 'circle59': 'drainPivot',
    'rect269': 'roHotBox', 'readout-example': 'roColdBox',
    'circle3': 'tiHotDial', 'circle56': 'tiColdDial',
    'path327': 'cwOut', 'path328': 'cwIn',
    'g267': 'coolerFull', 'layer7': 'coolerCut',
}

HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else HERE + "/../assets/plan-23 new.svg"
target = sys.argv[2] if len(sys.argv) > 2 else HERE + "/../animations/plan-23.html"
root = ET.parse(src).getroot()

def drop(parent, pred):
    for c in list(parent):
        if pred(c): parent.remove(c)
        else: drop(c, pred)

drop(root, lambda e: e.tag in (f'{{{SOD}}}namedview', f'{{{SVG}}}metadata')
     or e.get('id') == 'layer-guides'
     or e.tag.startswith(f'{{{INK}}}'))

for e in root.iter():
    for k in list(e.attrib):
        if k.startswith(f'{{{INK}}}') or k.startswith(f'{{{SOD}}}'):
            del e.attrib[k]
    if e.get('id') in RENAME:
        e.set('id', RENAME[e.get('id')])

missing = set(RENAME.values()) - {e.get('id') for e in root.iter()}
assert not missing, missing

# shaft rotation overlay: pattern stripes clipped to the shaft outline, drawn right above it
moving = root.find(f".//*[@id='layer-moving']")
idx = list(moving).index(moving.find("*[@id='shaft']"))
spin = ET.fromstring(
    f'<g xmlns="{SVG}" xmlns:xlink="{XL}" clip-path="url(#clipShaft)">'
    '<rect id="shaftSpin" x="180" y="700" width="380" height="140" fill="url(#pSpin)"/></g>')
moving.insert(idx + 1, spin)
defs = root.find(f'{{{SVG}}}defs')
defs.append(ET.fromstring(
    f'<clipPath xmlns="{SVG}" xmlns:xlink="{XL}" id="clipShaft"><use xlink:href="#shaft"/></clipPath>'))
defs.append(ET.fromstring(
    f'<pattern xmlns="{SVG}" id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse">'
    '<path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>'))

body = ''.join(ET.tostring(c, encoding='unicode') for c in root)
body = body.replace(f' xmlns="{SVG}"', '').replace(f' xmlns:xlink="{XL}"', '')
body = re.sub(r'\n\s*\n', '\n', body)

# layers the animation code draws into, on top of the artwork
OVERLAY = """
  <g id="anim">
    <g id="gas" opacity="0">
      <rect id="gasRect" x="546" y="216" width="280" height="14" rx="7" fill="#eef2f5" stroke="#b8c2cb" stroke-width="2"/>
      <text id="gasText" class="gas-label" x="686" y="256" text-anchor="middle">gas pocket</text>
    </g>
    <g id="ventPuffs"></g>
    <text id="roHot" class="ro" x="603.5" y="170" text-anchor="middle">-</text>
    <text id="roCold" class="ro" x="777.9" y="947" text-anchor="middle">-</text>
    <g id="bubbles"></g>
    <g id="chevrons"></g>
    <g id="highlights"></g>
  </g>"""
svg = ('<svg id="art" viewBox="0 0 1980 1080" xmlns="http://www.w3.org/2000/svg" '
       'xmlns:xlink="http://www.w3.org/1999/xlink" aria-label="API Plan 23 schematic">\n'
       + body + OVERLAY + '\n</svg>')

html = open(target, encoding='utf-8').read()
a, b = html.index('<!--SVG-START-->'), html.index('<!--SVG-END-->')
html = html[:a] + '<!--SVG-START-->\n' + svg + '\n' + html[b:]
open(target, 'w', encoding='utf-8').write(html)
print('ok', len(svg), 'bytes of svg')
