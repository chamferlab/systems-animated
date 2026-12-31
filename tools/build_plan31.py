"""Build the drawing for Plans 31 and 41 and inline it into animations/plan-31-41.html.

usage: python3 tools/build_plan31.py [source.svg] [target.html]
Pump, single seal, cooler and cooling water lines come from assets/plan-23 new.svg, as in Plan 21
(see tools/pump_art.py). The cyclone separator is drawn after lesson 3, slide 41 of the course.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import sys
from pump_art import HERE, SRC, SVG, add, load_pump, spin_shaft, write_page
import xml.etree.ElementTree as ET

src = sys.argv[1] if len(sys.argv) > 1 else SRC
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-31-41.html'

RENAME = {'path269': 'chamberTop', 'path270': 'chamberBot', 'path1992': 'product', 'path9209': 'shaft',
          'path150': 'pipeHot2', 'path151': 'pipeCold2', 'path327': 'cwOut', 'path328': 'cwIn',
          'path20356': 'shellWater', 'g267': 'coolerFull', 'layer7': 'coolerCut'}
# Plan 23 only: gauges, readouts, valves
DROP_IDS = {'circle3', 'rect3', 'g60', 'rect4', 'valve-example-lever', 'valve-example-pivot',
            'rect269', 'readout-example', 'circle56', 'rect56', 'g61', 'rect58', 'g59', 'circle59', 'layer-guides'}
SHIFT = 'translate(0 -50)'
root = load_pump(src, RENAME, DROP_IDS)

# ---- piping: under the equipment, so pipe ends hide behind the casing; the cooler and its lines are Plan 41 only ----
piping = root.find(".//*[@id='layer-piping']")
KEEP = {'pipeHot2', 'pipeCold2', 'cwOut', 'cwIn'}
g41 = ET.Element(f'{{{SVG}}}g', {'class': 'g41'})
for c in list(piping):
    piping.remove(c)
    if c.get('id') in KEEP:
        c.set('transform', (SHIFT + ' ' + c.get('transform', '')).strip()); g41.append(c)
add(piping, '''
  <path d="M176 440 V 116" class="pp" stroke-width="16"/><path d="M176 227 H 392" class="pp" stroke-width="12"/>
  <path class="pcl g31" d="M480 140 V 116 Q 480 100 496 100 H 741 Q 757 100 757 116 V 536 Q 757 552 741 552 H 320 Q 304 552 304 568 V 660" stroke-width="12"/>
  <path class="pcl g41" d="M480 140 V 116 Q 480 100 496 100 H 841 Q 857 100 857 116 V 281" stroke-width="12"/>
  <path class="pfl g41" d="M857 486 V 536 Q 857 552 841 552 H 320 Q 304 552 304 568 V 660" stroke-width="12"/>''')
piping.append(g41)
parents = {c: p for p in root.iter() for c in p}
for cid in ('coolerFull', 'coolerCut'):
    e = root.find(f".//*[@id='{cid}']"); p = parents[e]; k = list(p).index(e)
    w = ET.Element(f'{{{SVG}}}g', {'transform': SHIFT, 'class': 'g41'})
    p.remove(e); w.append(e); p.insert(k, w)

defs = root.find(f'{{{SVG}}}defs')
spin_shaft(root, defs)
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <clipPath id="clipCav"><path d="M-45 82 H 45 V 150 L 9 395 V 500 H -9 V 395 L -45 150 Z"/></clipPath>
  <clipPath id="clipBig"><rect x="642" y="592" width="391" height="466" rx="10"/></clipPath>
  <clipPath id="clipFace"><rect x="1060" y="622" width="465" height="184" rx="6"/></clipPath>
  <g id="cyc">
    <path d="M-150 117 H -90" class="pp" stroke-width="20"/><path d="M0 -45 V 4" class="pcl" stroke-width="22"/><path d="M0 450 V 505" class="pso" stroke-width="20"/>
    <path d="M-95 70 H 95 V 185 H 62 L 25 372 H 38 V 455 H -38 V 372 H -25 L -62 185 H -95 Z" class="gl2"/>
    <path d="M-105 0 H 105 V 70 H -105 Z" class="gl1"/>
    <path d="M-97 104 H -40 V 130 H -97 Z" class="pr"/><path d="M-45 82 H 45 V 150 L 9 395 V 458 H -9 V 395 L -45 150 Z" class="pr"/>
    <path d="M-45 82 H 45 V 150 L 9 395 V 458 M -9 458 V 395 L -45 150 V 130 M -45 104 V 82 M -95 104 H -45 M -95 130 H -45" fill="none" stroke="#3f474e" stroke-width="3"/>
    <path d="M-19 60 H 19 V 130 H -19 Z" class="gl1"/><path d="M-13 -4 V 38 L -8 58 V 132 H 8 V 58 L 13 38 V -4 Z" class="cl"/>
    <g fill="#cfd5da" stroke="#4a525a" stroke-width="2.5"><rect x="-28" y="-24" width="56" height="24" rx="2"/><rect x="-119" y="97" width="24" height="40" rx="2"/><rect x="-26" y="455" width="52" height="22" rx="2"/><rect x="-92" y="-13" width="26" height="13"/><rect x="66" y="-13" width="26" height="13"/></g>
  </g>''')

def gauge(x, y, i, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#8a9299" stroke-width="4.5"/><g id="{i}"><path d="M{x} {y} V {y - r + 6}" stroke="#1c2630" stroke-width="3" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="2.8" fill="#1c2630"/>')
def readout(x, y, i, w=122):
    return f'<rect x="{x}" y="{y - 16}" width="{w}" height="32" rx="4" fill="#1c2630"/><text id="{i}" class="ro" x="{x + w / 2}" y="{y + 6}" text-anchor="middle">-</text>'
def small(x, y, i, to):    # small readout with a stem to the pipe
    return f'<path d="M{x + 37} {y + 26} V {to}" stroke="#8a9299" stroke-width="4"/><rect x="{x}" y="{y}" width="74" height="28" rx="4" fill="#1c2630"/><text id="{i}" class="ro sm" x="{x + 37}" y="{y + 20}" text-anchor="middle">-</text>'

OVERLAY = f'''
  <g>
    <path d="M506 458 L 640 640" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <path id="pSol" d="M480 440 V 474 Q 480 490 464 490 H 101 Q 85 490 85 506 V 690" fill="none" stroke="#fff" stroke-width="18"/>
    <path d="M480 440 V 474 Q 480 490 464 490 H 101 Q 85 490 85 506 V 690" class="pso" stroke-width="12"/>
    <rect x="75" y="674" width="20" height="16" rx="2" fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5"/><rect x="294" y="636" width="20" height="16" rx="2" fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5"/>
    <g transform="translate(480 155) scale(.62)"><use xlink:href="#cyc"/></g>
    {small(240, 182, 'roIn', 222)}{small(300, 446, 'roSo', 484)}
    <path d="M690 545 V 518" stroke="#8a9299" stroke-width="6"/>{gauge(690, 496, 'ndT', 22)}<rect x="556" y="480" width="104" height="32" rx="4" fill="#1c2630"/><text id="roT" class="ro" x="608" y="502" text-anchor="middle">-</text>
    <path d="M430 536 V 546" stroke="#8a9299" stroke-width="4"/><rect x="376" y="508" width="108" height="30" rx="4" fill="#1c2630"/><text id="roQ" class="ro sm" x="430" y="529" text-anchor="middle">-</text>
    <!-- cyclone, enlarged -->
    <rect x="640" y="590" width="395" height="470" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipBig)"><g id="big" transform="translate(835 640) scale(.88)"><use xlink:href="#cyc"/>
      <g clip-path="url(#clipCav)"><path id="hxO" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4"/><path id="hxI" fill="none" stroke="#ffe9dc" stroke-width="5"/><path id="pile" class="so"/></g>
      <g id="wearM" stroke="#1c2630" stroke-width="3" fill="none"><path d="M45 128 l 8 8 l -9 9 l 10 8 l -11 10 M -44 160 l -9 8 l 11 9 l -10 11 l 12 8 M 36 215 l 9 9 l -13 9"/></g>
      <g id="grains"></g></g></g>
    <!-- seal faces, enlarged -->
    <g id="facePanel"><rect x="1050" y="590" width="485" height="226" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
      <g clip-path="url(#clipFace)"><rect x="1060" y="622" width="465" height="184" class="fl"/><rect x="1060" y="772" width="465" height="40" fill="#fff"/>
        <path id="ringR" class="rot"/><path id="ringS" class="sta"/><g id="debris"></g></g></g>
    <g id="leaks"></g>
    <g id="detailCover" style="display:none"><rect x="650" y="622" width="375" height="428" rx="6" fill="#e9eef2"/><rect x="1060" y="622" width="465" height="184" rx="6" fill="#e9eef2"/>
      <g font-size="17" font-weight="600" fill="#5b6875" text-anchor="middle"><text x="837" y="840">Hidden during the exercise</text><text x="1292" y="720">Hidden during the exercise</text></g></g>
    <!-- trend -->
    <g><rect x="1095" y="864" width="395" height="176" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g>
      <path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/><path id="trN" fill="none" stroke="#8a5a1c" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
write_page(root, OVERLAY, target, 'API Plans 31 and 41 schematic')
