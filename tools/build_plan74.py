"""Build the drawing for Plan 74 and inline it into animations/plan-74.html.

usage: python3 tools/build_plan74.py [source.svg] [target.html]
Pump and valves come from tools/pump_art.py. The seal is the face-to-face arrangement of the course
(lesson 4, slide 17): one turning ring in the middle, a spring-loaded stationary ring on each side.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import sys
from pump_art import HERE, SRC, add, load_pump, spin_shaft, spring, valve, write_page

src = sys.argv[1] if len(sys.argv) > 1 else SRC
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-74.html'
root = load_pump(src)

# ---- piping: under the equipment, so pipe ends hide behind the casing ----
piping = root.find(".//*[@id='layer-piping']")
for c in list(piping): piping.remove(c)
add(piping, '''
  <path d="M176 440 V 116" class="pp" stroke-width="16"/>
  <path id="p74" d="M1120 190 H 366 Q 349 190 349 207 V 656" class="pn" stroke-width="10"/>
  <path d="M349 890 V 984" class="pg" stroke-width="10"/>
''')
add(root.find(".//*[@id='layer-fluids']"), '''
  <rect x="186" y="694" width="94" height="49" class="pr"/><rect x="186" y="803" width="94" height="49" class="pr"/>''')

# ---- the seal: one side, drawn for the pump side and mirrored about x = 1024 for the outer side ----
SIDE = f'''
    <rect x="776" y="460" width="14" height="90" class="hold"/>{spring(618, 486)}<path d="M607 472 H 776 M 607 538 H 776" stroke="#8a939b" stroke-width="3"/>
    <path d="M790 460 H 948 V 506 H 959 V 560 H 948 V 573 H 880 V 550 H 824 V 520 H 790 Z" class="sta"/>
    <circle cx="807" cy="535" r="14" class="oring"/>'''
MIRROR = 'transform="translate(2048 0) scale(-1 1)"'

def port(x, plug):
    top = f'<path d="M{x} 118 H {x + 82} V 215 H {x} Z" class="plug"/>' if plug else ''
    y = 427 if x < 1000 else 381
    return (f'<path d="M{x} 129 H {x + 82} V 281 L {x + 74} 291 V {y + 2} H {x + 8} V 291 L {x} 281 Z" class="ga"/>'
            f'<path d="M{x} 129 V 281 L {x + 8} 291 V {y} M {x + 82} 129 V 281 L {x + 74} 291 V {y}" stroke="#4a525a" stroke-width="3" fill="none"/>{top}')

def half(i):
    return f'''
  <g id="{i}">
    <path d="M437 362 H 743 V 565 H 959 V 600 H 541 V 632 H 437 Z" class="pr"/><path d="M850 545 H 959 V 600 H 850 Z" class="pr"/>
    <path d="M1089 545 H 1198 V 565 H 1513 V 600 H 1089 Z" fill="#fff"/>
    <path d="M607 438 H 685 V 427 H 935 V 381 H 1370 V 438 H 1441 V 550 H 1105 V 506 H 943 V 550 H 607 Z" class="ga"/>
    <path d="M541 357 H 743 V 163 H 769 V 129 H 969 V 357 H 935 V 427 H 685 V 438 H 607 V 550 H 860 V 573 H 541 Z" class="gl1"/>
    <path d="M969 163 H 994 V 129 H 1513 V 573 H 1188 V 550 H 1441 V 438 H 1370 V 381 H 943 V 357 H 969 Z" class="gl2"/>
    {port(809, 1)}{port(1096, 0)}
    <ellipse cx="756" cy="333" rx="11" ry="17" class="oring"/><ellipse cx="981" cy="333" rx="11" ry="17" class="oring"/>
    <path d="M541 597 H 895 V 587 H 959 V 597 H 1639 V 632 H 541 Z" class="slv"/>
    <rect x="910" y="602" width="38" height="30" class="pr"/><circle cx="929" cy="618" r="14" class="oring"/>
    <path d="M959 438 H 1089 V 597 H 959 Z" class="rot"/>
    <rect x="959" y="449" width="34" height="131" class="face"/><rect x="1055" y="449" width="34" height="131" class="face"/>
    <g>{SIDE}</g><g {MIRROR}>{SIDE}</g>
    <path d="M1537 504 H 1656 V 622 H 1639 V 597 H 1537 Z" class="col"/>
    <path d="M1566 504 H 1624 V 621 L 1609 637 L 1595 624 L 1580 637 L 1566 621 Z" class="scr"/>
    <path d="M1513 352 H 1528 V 466 H 1513 Z M1528 362 H 1570 L 1580 376 V 442 L 1570 456 H 1528 Z" class="scr"/>
    <path d="M1528 392 H 1580 M 1528 426 H 1580" stroke="#4a525a" stroke-width="3"/>
  </g>'''
defs = root.find('{http://www.w3.org/2000/svg}defs')
add(defs, half('seal74'))
add(root.find(".//*[@id='layer-equipment']"), '''
  <g transform="translate(278 742) scale(.18) translate(-743 -632)"><use xlink:href="#seal74"/></g>
  <g transform="translate(278 804) scale(.18 -.18) translate(-743 -632)"><use xlink:href="#seal74"/></g>''')
spin_shaft(root, defs)
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <pattern id="pSpinD" width="26" height="60" patternUnits="userSpaceOnUse"><path d="M0 60 L26 0" stroke="#ffffff" stroke-opacity=".4" stroke-width="6"/></pattern>
  <linearGradient id="gGlass"><stop offset="0" stop-color="#8fb9d6"/><stop offset=".4" stop-color="#dcedf8"/><stop offset="1" stop-color="#8fb9d6"/></linearGradient>
  <clipPath id="clipDet"><rect x="665" y="606" width="860" height="314" rx="6"/></clipPath>
  <clipPath id="clipShaftD"><rect x="240" y="632" width="1560" height="190"/></clipPath>''')

def check(x, y, to):   # check valve, flow in direction "to" (+1 right, -1 left)
    return (f'<g transform="translate({x} {y}) scale({to} 1)"><rect x="-16" y="-12" width="32" height="24" rx="4" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/>'
            '<path d="M-8 -7 V 7 L 7 0 Z M 8 -7 V 7" fill="#4f5a64" stroke="#4f5a64" stroke-width="2.5"/></g>')
def gauge(x, y, i, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#8a9299" stroke-width="4.5"/><g id="{i}"><path d="M{x} {y} V {y - r + 6}" stroke="#1c2630" stroke-width="3" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="2.8" fill="#1c2630"/>')
def readout(x, y, i, w=122):
    return f'<rect x="{x}" y="{y - 16}" width="{w}" height="32" rx="4" fill="#1c2630"/><text id="{i}" class="ro" x="{x + w / 2}" y="{y + 6}" text-anchor="middle">-</text>'
arrow = lambda x, y: f'<path d="M{x} {y - 12} L {x + 20} {y} L {x} {y + 12} Z" fill="#aab3ba"/>'
fit = lambda x, y: f'<rect x="{x - 9}" y="{y}" width="18" height="16" rx="2"/>'

OVERLAY = f'''
  <g>
    <g fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">{fit(349, 636)}{fit(349, 894)}</g>
    <!-- nitrogen panel -->
    <rect x="440" y="104" width="650" height="160" rx="8" fill="#eceff2" stroke="#b9c2c9" stroke-width="1.5"/>
    <path d="M1120 190 H 436" class="pn" stroke-width="10"/>
    <text x="1078" y="124" font-size="14" font-weight="600" fill="#5b6875" text-anchor="end">Nitrogen panel</text>
    {valve(1052, 190, 'valveIn')}
    <g id="filter"><rect x="962" y="173" width="36" height="16" rx="3" fill="#c9cfd4" stroke="#4f5a64" stroke-width="1.5"/><rect x="966" y="189" width="28" height="42" rx="6" fill="url(#gGlass)" stroke="#4f5a64" stroke-width="1.5"/><rect id="element" x="973" y="190" width="14" height="30" rx="2" fill="#fff" stroke="#8a9299"/><path d="M980 231 V 240" stroke="#8a9299" stroke-width="5"/>{valve(980, 247, 'valveFd', ' rotate(90) scale(.6)')}</g>
    <g id="regul"><rect x="862" y="178" width="36" height="24" rx="4" fill="#4f5a64"/><path d="M868 178 L 873 151 H 887 L 892 178 Z" fill="#6b737b" stroke="#3f474e"/><rect x="871" y="143" width="18" height="9" rx="2" fill="#3f474e"/></g>
    <g id="flowm"><rect x="775" y="155" width="30" height="70" rx="4" fill="#fff" stroke="#4f5a64" stroke-width="2"/><path d="M784 162 L 786 218 H 794 L 796 162 Z" fill="#dcedf8" stroke="#8fb9d6"/><path id="float" d="M785 215 h 10 l -5 7 z" fill="#c62f2f"/></g>
    <path d="M712 155 V 186" stroke="#8a9299" stroke-width="5"/><rect x="658" y="123" width="108" height="32" rx="4" fill="#1c2630"/><text id="roN" class="ro" x="712" y="145" text-anchor="middle">-</text><circle id="ledN" cx="648" cy="139" r="6" fill="#3ec46d"/>
    <path d="M586 172 V 186" stroke="#8a9299" stroke-width="5"/>{gauge(586, 152, 'ndP', 20)}<rect x="534" y="215" width="104" height="32" rx="4" fill="#1c2630"/><path d="M586 194 V 215" stroke="#8a9299" stroke-width="5"/><text id="roP" class="ro" x="586" y="237" text-anchor="middle">-</text>
    {check(478, 190, -1)}
    <!-- drain -->
    {valve(349, 938, 'valveD', ' rotate(90) scale(.8)')}<rect x="338" y="982" width="22" height="8" rx="2" fill="#9aa1a8" stroke="#5f676e"/>
    <!-- pressure steps -->
    <g id="steps"><rect x="470" y="296" width="680" height="258" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
      <text x="486" y="320" font-size="14" font-weight="600" fill="#5b6875">PRESSURE FROM THE PUMP TO THE AIR</text>
      <path d="M500 518 H 1120" stroke="#8a9299" stroke-width="2"/>
      <rect id="colC" x="520" width="160" class="pr"/><rect id="colN" x="730" width="160" class="ga"/><rect x="940" y="515" width="160" height="3" fill="#8a9299"/>
      <g font-size="16" font-weight="700" fill="#1c2630" text-anchor="middle"><text id="colCt" x="600"/><text id="colNt" x="810"/><text x="1020" y="508">0 barg</text></g>
      <g font-size="14" fill="#5b6875" text-anchor="middle"><text x="600" y="540">product in the pump</text><text x="810" y="540">nitrogen between the seals</text><text x="1020" y="540">air</text></g>
      <g id="arI" transform="translate(705 480)"><path d="M18 -7 H -4 V -15 L -20 0 L -4 15 V 7 H 18 Z"/></g><g id="arO" transform="translate(915 480)"><path d="M-18 -7 H 4 V -15 L 20 0 L 4 15 V 7 H -18 Z"/></g>
    </g>
    <!-- enlarged section -->
    <path d="M430 652 L 655 572 M 440 742 L 655 930" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <rect x="655" y="572" width="880" height="358" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipDet)"><g transform="translate(690 606) scale(.57) translate(-285 -104)">
      <rect x="240" y="632" width="1560" height="190" fill="#b3b3b3"/><rect id="detSpin" x="240" y="560" width="1560" height="330" fill="url(#pSpinD)" clip-path="url(#clipShaftD)"/>
      <rect x="437" y="362" width="310" height="270" class="pr"/><rect x="295" y="624" width="150" height="8" class="pr"/>
      <path d="M743 84 Q 715 118 655 137 Q 470 190 372 240 Q 300 290 295 400 V 442 H 389 V 362 H 743 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/>
      <path d="M295 442 H 389 V 362 H 437 V 624 H 295 Z" fill="#b3b3b3" stroke="#5f676e" stroke-width="2"/>
      <use xlink:href="#seal74"/>
      <path d="M240 632 H 1800" stroke="#5f676e" stroke-width="2"/>
    </g></g>
    <g id="leaks"></g>
    <g id="detailCover" style="display:none"><rect x="665" y="606" width="860" height="314" rx="6" fill="#e9eef2"/><text x="1095" y="770" text-anchor="middle" font-size="19" font-weight="600" fill="#5b6875">The section is hidden during the exercise.</text></g>
    <!-- trend -->
    <g><rect x="705" y="956" width="780" height="88" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g>
      <path id="trAl" stroke="#2e9e57" stroke-width="1.5" stroke-dasharray="6 5"/><path id="trN" fill="none" stroke="#2e9e57" stroke-width="3"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/><path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
write_page(root, OVERLAY, target, 'API Plan 74 schematic')
