"""Build the Plan 11 drawing from the Plan 23 Inkscape artwork and inline it into animations/plan-11.html.

usage: python3 tools/build_plan11.py [source.svg] [target.html]
Reuses pump, seal and bearing housing from assets/plan-23 new.svg, drops the Plan 23 loop
(cooler, piping, gauges, valves) and adds the Plan 11 piping and overlays.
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

RENAME = {'path269': 'chamberTop', 'path270': 'chamberBot', 'path1992': 'product', 'path9209': 'shaft'}
# Plan 23 only: cooler, cut-away, gauges, readouts, valves
DROP_IDS = {'g267', 'layer7', 'circle3', 'rect3', 'g60', 'rect4', 'valve-example-lever', 'valve-example-pivot',
            'rect269', 'readout-example', 'circle56', 'rect56', 'g61', 'rect58', 'g59', 'circle59', 'layer-guides'}

HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else HERE + '/../assets/plan-23 new.svg'
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-11.html'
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

# Plan 11 piping goes in the piping layer, under the equipment, so pipe ends hide behind the casing
PIPE = 'fill="none" stroke-width="16" stroke-linecap="butt" stroke-linejoin="round"'
PIPING = f"""<g xmlns="{SVG}" id="layer-piping">
  <path id="pipeDis" d="M176 440 V 126" stroke="#e9b27a" {PIPE}/>
  <path id="pipeFlush" d="M176 236 H 286 Q 304 236 304 254 V 660" stroke="#e9b27a" {PIPE}/>
  <path id="piStem" d="M304 520 H 350" stroke="#8a9299" stroke-width="8" fill="none"/>
</g>"""
piping = root.find(f".//*[@id='layer-piping']")
idx = list(root).index(piping)
root.remove(piping)
root.insert(idx, ET.fromstring(PIPING))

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
defs.append(ET.fromstring(
    f'<clipPath xmlns="{SVG}" id="clipInset"><rect x="580" y="196" width="500" height="150"/></clipPath>'))

body = ''.join(ET.tostring(c, encoding='unicode') for c in root)
body = body.replace(f' xmlns="{SVG}"', '').replace(f' xmlns:xlink="{XL}"', '')
body = re.sub(r'\n\s*\n', '\n', body)

OVERLAY = """
  <g id="plan11">
    <!-- orifice in the flush line -->
    <g id="orifice">
      <rect x="282" y="386" width="44" height="10" rx="2" fill="#9aa1a8" stroke="#5f676e" stroke-width="1.5"/>
      <rect x="282" y="404" width="44" height="10" rx="2" fill="#9aa1a8" stroke="#5f676e" stroke-width="1.5"/>
      <rect x="284" y="396" width="62" height="8" rx="1.5" fill="#4f5a64"/>
      <text x="350" y="404" font-size="13" font-weight="700" fill="#4f5a64">RO</text>
    </g>
    <!-- pressure indicator downstream of the orifice -->
    <g id="pi">
      <circle cx="377" cy="520" r="27" fill="#fff" stroke="#8a9299" stroke-width="5"/>
      <path d="M359 538 A25 25 0 1 1 395 538" fill="none" stroke="#c9cfd4" stroke-width="2"/>
      <g id="piNeedle"><path d="M377 520 L377 500" stroke="#1c2630" stroke-width="4" stroke-linecap="round"/></g>
      <circle cx="377" cy="520" r="3.5" fill="#1c2630"/>
      <text x="377" y="563" font-size="12" font-weight="700" fill="#5b6875" text-anchor="middle">PI</text>
      <rect x="412" y="503" width="118" height="34" rx="4" fill="#1c2630"/>
      <text id="roPi" class="ro" x="471" y="527" text-anchor="middle">-</text>
    </g>
    <!-- orifice close-up -->
    <g id="inset">
      <path d="M326 400 L 580 196 M326 400 L 580 346" stroke="#9aa1a8" stroke-width="1.5" stroke-dasharray="5 5" fill="none"/>
      <rect x="580" y="196" width="500" height="150" rx="10" fill="#f4f7f9" stroke="#c9cfd4" stroke-width="2"/>
      <g clip-path="url(#clipInset)">
        <rect id="insetFluid" x="580" y="231" width="500" height="80" fill="#f6d2a8"/>
        <rect x="580" y="214" width="500" height="17" fill="#9aa1a8"/>
        <rect x="580" y="311" width="500" height="17" fill="#9aa1a8"/>
        <g id="insetDots"></g>
        <rect id="plateTop" x="826" y="214" width="12" height="40" fill="#4f5a64"/>
        <rect id="plateBot" x="826" y="288" width="12" height="40" fill="#4f5a64"/>
        <g id="debris"></g>
      </g>
      <text x="596" y="188" font-size="15" font-weight="700" fill="#5b6875">FLOW CONTROL ORIFICE (close-up)</text>
      <text x="600" y="368" font-size="14" fill="#5b6875">from discharge</text>
      <text id="insetP1" x="600" y="386" font-size="15" font-weight="700" fill="#1c2630">-</text>
      <text x="1060" y="368" font-size="14" fill="#5b6875" text-anchor="end">to seal chamber</text>
      <text id="insetP2" x="1060" y="386" font-size="15" font-weight="700" fill="#1c2630" text-anchor="end">-</text>
      <text id="insetD" x="832" y="368" font-size="14" font-weight="700" fill="#0a86c8" text-anchor="middle">-</text>
    </g>
    <!-- pressure along the flush path -->
    <g id="chart">
      <text x="640" y="452" font-size="15" font-weight="700" fill="#5b6875">PRESSURE ALONG THE FLUSH PATH</text>
      <g id="chartGrid"></g>
      <path id="pvLine" d="" stroke="#e2412b" stroke-width="2.5" stroke-dasharray="8 6" fill="none"/>
      <text id="pvText" x="1120" y="0" font-size="13" font-weight="600" fill="#e2412b" text-anchor="end">-</text>
      <path id="pLine" d="" stroke="#0a86c8" stroke-width="4" fill="none" stroke-linejoin="round"/>
      <g id="pDots"></g>
    </g>
  </g>
  <g id="anim">
    <g id="bubbles"></g>
    <g id="chevrons"></g>
    <g id="highlights"></g>
  </g>"""
svg = ('<svg id="art" viewBox="0 0 1980 1080" xmlns="http://www.w3.org/2000/svg" '
       'xmlns:xlink="http://www.w3.org/1999/xlink" aria-label="API Plan 11 schematic">\n'
       + body + OVERLAY + '\n</svg>')

html = open(target, encoding='utf-8').read()
a, b = html.index('<!--SVG-START-->'), html.index('<!--SVG-END-->')
html = html[:a] + '<!--SVG-START-->\n' + svg + '\n' + html[b:]
open(target, 'w', encoding='utf-8').write(html)
print('ok', len(svg), 'bytes of svg')
