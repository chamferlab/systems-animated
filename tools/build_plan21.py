"""Build the Plan 21 drawing from the Plan 23 Inkscape artwork and inline it into animations/plan-21.html.

usage: python3 tools/build_plan21.py [source.svg] [target.html]
Reuses pump, seal, bearing housing, cooler and cooling water lines from assets/plan-23 new.svg
(cooler moved up by SHIFT), drops the closed loop, gauges and valves, and adds the Plan 21 piping.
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

RENAME = {'path269': 'chamberTop', 'path270': 'chamberBot', 'path1992': 'product', 'path9209': 'shaft',
          'path150': 'pipeHot2', 'path151': 'pipeCold2', 'path327': 'cwOut', 'path328': 'cwIn',
          'path20356': 'shellWater', 'g267': 'coolerFull', 'layer7': 'coolerCut'}
SHIFT = 'translate(0 -50)'   # room for the cooled line between cooler and bearing bracket
# Plan 23 only: gauges, readouts, valves
DROP_IDS = {'circle3', 'rect3', 'g60', 'rect4', 'valve-example-lever', 'valve-example-pivot',
            'rect269', 'readout-example', 'circle56', 'rect56', 'g61', 'rect58', 'g59', 'circle59', 'layer-guides'}

HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../assets/plan-23 new.svg'
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-21.html'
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

# Plan 21 piping goes in the piping layer, under the equipment, so pipe ends hide behind the casing
piping = root.find(".//*[@id='layer-piping']")
KEEP = {'pipeHot2', 'pipeCold2', 'cwOut', 'cwIn'}
for c in list(piping):
    if c.get('id') in KEEP: c.set('transform', (SHIFT + ' ' + c.get('transform', '')).strip())
    else: piping.remove(c)
for pid, d in (('pipeDis', 'M176 440 V 116'),
               ('pipeFlush', 'M176 173 H 839 Q 857 173 857 191 V 281'),
               ('pipeCool', 'M857 486 V 534 Q 857 552 839 552 H 322 Q 304 552 304 570 V 660')):
    piping.append(ET.fromstring(f'<path xmlns="{SVG}" id="{pid}" d="{d}" stroke="#e9b27a" fill="none" stroke-width="16"/>'))
# move both cooler drawings up (wrapped, because the page sets a transform on coolerCut itself)
parents = {c: p for p in root.iter() for c in p}
for cid in ('coolerFull', 'coolerCut'):
    e = root.find(f".//*[@id='{cid}']"); p = parents[e]; k = list(p).index(e)
    w = ET.Element(f'{{{SVG}}}g', {'transform': SHIFT})
    p.remove(e); w.append(e); p.insert(k, w)

# shaft rotation overlay, as in Plan 23
moving = root.find(f".//*[@id='layer-moving']")
i = list(moving).index(moving.find("*[@id='shaft']"))
moving.insert(i + 1, ET.fromstring(
    f'<g xmlns="{SVG}" clip-path="url(#clipShaft)">'
    '<rect id="shaftSpin" x="180" y="700" width="380" height="140" fill="url(#pSpin)"/></g>'))
defs = root.find(f'{{{SVG}}}defs')
defs.append(ET.fromstring(
    f'<clipPath xmlns="{SVG}" xmlns:xlink="{XL}" id="clipShaft"><use xlink:href="#shaft"/></clipPath>'))
defs.append(ET.fromstring(
    f'<pattern xmlns="{SVG}" id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse">'
    '<path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>'))

body = ''.join(ET.tostring(c, encoding='unicode') for c in root)
body = body.replace(f' xmlns="{SVG}"', '').replace(f' xmlns:xlink="{XL}"', '')
body = re.sub(r'\n\s*\n', '\n', body)

OVERLAY = """
  <g id="plan21">
    <g id="orifice">
      <rect x="426" y="151" width="10" height="44" rx="2" fill="#9aa1a8" stroke="#5f676e" stroke-width="1.5"/>
      <rect x="444" y="151" width="10" height="44" rx="2" fill="#9aa1a8" stroke="#5f676e" stroke-width="1.5"/>
      <rect x="436" y="153" width="8" height="62" rx="1.5" fill="#4f5a64"/>
      <text x="440" y="231" font-size="13" font-weight="700" fill="#4f5a64" text-anchor="middle">RO</text>
    </g>
    <g id="ti">
      <path d="M600 545 V 518" stroke="#8a9299" stroke-width="8"/>
      <circle cx="600" cy="492" r="27" fill="#fff" stroke="#8a9299" stroke-width="5"/>
      <g id="tiNeedle"><path d="M600 492 V 472" stroke="#1c2630" stroke-width="4" stroke-linecap="round"/></g>
      <circle cx="600" cy="492" r="3.5" fill="#1c2630"/>
      <text x="600" y="456" font-size="12" font-weight="700" fill="#5b6875" text-anchor="middle">TI</text>
      <rect x="636" y="475" width="110" height="34" rx="4" fill="#1c2630"/>
      <text id="roTi" class="ro" x="691" y="499" text-anchor="middle">-</text>
    </g>
    <g id="chart">
      <text x="700" y="800" font-size="15" font-weight="700" fill="#5b6875">TEMPERATURE ALONG THE FLUSH PATH</text>
      <g id="chartGrid"></g>
      <path id="satLine" d="" stroke="#e2412b" stroke-width="2.5" stroke-dasharray="8 6" fill="none"/>
      <text id="satText" font-size="13" font-weight="600" fill="#e2412b" text-anchor="middle">-</text>
      <path id="tLine" d="" stroke="#0a86c8" stroke-width="4" fill="none" stroke-linejoin="round"/>
      <g id="tVals"></g>
    </g>
  </g>
  <g id="anim">
    <g id="bubbles"></g>
    <g id="chevrons"></g>
    <g id="highlights"></g>
  </g>"""
svg = ('<svg id="art" viewBox="0 0 1980 1080" xmlns="http://www.w3.org/2000/svg" '
       'xmlns:xlink="http://www.w3.org/1999/xlink" aria-label="API Plan 21 schematic">\n'
       + body + OVERLAY + '\n</svg>')

html = open(target, encoding='utf-8').read()
a, b = html.index('<!--SVG-START-->'), html.index('<!--SVG-END-->')
html = html[:a] + '<!--SVG-START-->\n' + svg + '\n' + html[b:]
open(target, 'w', encoding='utf-8').write(html)
print('ok', len(svg), 'bytes of svg')
