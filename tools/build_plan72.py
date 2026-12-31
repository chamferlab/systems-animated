"""Build the drawing for Plans 72, 75 and 76 and inline it into animations/plan-72-75-76.html.

usage: python3 tools/build_plan72.py [source.svg] [target.html]
Pump, seal parts and valves come from tools/pump_art.py. The seal is the one of Plan 52, with a dry-running
containment seal outside; upper half (vent and nitrogen connection) and lower half (drain) differ.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import sys
from pump_art import HERE, RING, SRC, add, flexible, load_pump, spin_shaft, valve, write_page

src = sys.argv[1] if len(sys.argv) > 1 else SRC
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-72-75-76.html'
root = load_pump(src)

# ---- piping: under the equipment, so pipe ends hide behind the casing ----
piping = root.find(".//*[@id='layer-piping']")
for c in list(piping): piping.remove(c)
add(piping, '''
  <path d="M176 440 V 116" class="pp" stroke-width="16"/>
  <path d="M176 372 H 296 Q 312 372 312 388 V 656" class="pp" stroke-width="10"/>
  <g class="g76"><path id="p76" d="M356 656 V 158 Q 356 140 374 140 H 1118" class="pg" stroke-width="10"/><path d="M470 140 V 178" class="pg" stroke-width="7"/></g>
  <g class="g72"><path id="p72" d="M1120 275 H 398 Q 380.5 275 380.5 292 V 656" class="pn" stroke-width="10"/></g>
  <g class="g75"><path id="p75d" d="M356 890 V 1012" class="pg" stroke-width="10"/><path id="p75" d="M580 1014 H 610 Q 626 1014 626 998 V 448 Q 626 430 644 430 H 1118" class="pg" stroke-width="10"/></g>
''')
add(root.find(".//*[@id='layer-fluids']"), '''
  <rect x="186" y="694" width="94" height="49" class="pr"/><rect x="186" y="803" width="94" height="49" class="pr"/>''')

# ---- the seal ----
def port(x, w, cls, plug):
    return (f'<rect x="{x}" y="129" width="{w}" height="299" class="{cls}"/><path d="M{x} 129 V 427 M {x + w} 129 V 427" stroke="#4a525a" stroke-width="3" fill="none"/>'
            f'<path d="M{x} 118 H {x + w} V 215 H {x} Z" class="plug {plug}"/>')

def half(i, ports, extra=''):
    return f'''
  <g id="{i}">
    <path d="M743 362 H 834 V 440 H 850 V 480 H 834 V 536 H 743 L 730 526 H 470 V 632 H 437 V 362 Z" class="pr"/>
    <path d="M743 545 V 535 H 931 V 505 H 985 V 415 H 1110 V 427 H 1359 V 490 H 1375 V 506 H 1359 V 556 H 1257 V 569 H 1246 L 1246 545 Z" class="ga"/>
    {extra}
    <path d="M1257 556 H 1359 V 552 H 1532 V 569 H 1257 Z" fill="#fff"/>
    <path d="M766 129 H 1110 V 415 H 985 V 505 H 931 V 464 H 850 V 440 H 829 V 391 H 704 V 362 H 743 V 153 H 766 Z" class="gl1"/>
    <path d="M862 129 H 1004 V 336 H 875 L 829 391 V 421 H 770 V 391 L 862 290 Z" class="pr" opacity=".85"/>
    <path d="M862 129 V 290 L 770 391 M 829 391 L 875 336 H 1004 V 129" fill="none" stroke="#4a525a" stroke-width="3" stroke-dasharray="12 8"/>
    <path d="M1134 129 H 1489 V 552 H 1470 V 529 H 1456 V 490 H 1359 V 427 H 1097 V 415 H 1110 V 153 H 1134 Z" class="gl2"/>
    {ports}
    <rect x="1232" y="426" width="26" height="28" class="bush"/>
    <rect x="850" y="468" width="81" height="68" class="sta"/><rect x="834" y="480" width="17" height="56" class="sta"/>
    <rect x="1375" y="494" width="81" height="68" class="sta"/><rect x="1359" y="506" width="17" height="56" class="sta"/>
    <ellipse cx="883" cy="479" rx="17" ry="13" class="oring"/><ellipse cx="1408" cy="504" rx="17" ry="13" class="oring"/>
    <ellipse cx="753" cy="331" rx="11" ry="16" class="oring"/><ellipse cx="1122" cy="336" rx="11" ry="16" class="oring"/>
    <path d="M470 526 H 730 L 743 545 H 1246 L 1257 569 H 1653 V 632 H 470 Z" class="slv"/>
    <rect x="529" y="592" width="58" height="40" class="pr"/><circle cx="558" cy="611" r="20" class="oring"/>
    {flexible(0, 0, RING)}
    {flexible(525, 18, RING)}
    <path d="M1532 497 H 1671 V 581 H 1653 V 569 H 1532 Z" class="col"/>
    <path d="M1561 497 H 1623 V 621 L 1608 637 L 1592 624 L 1577 637 L 1561 621 Z" class="scr"/>
    <path d="M1489 352 H 1504 V 466 H 1489 Z M1504 362 H 1546 L 1556 376 V 442 L 1546 456 H 1504 Z" class="scr"/>
    <path d="M1504 392 H 1556 M 1504 426 H 1556" stroke="#4a525a" stroke-width="3"/>
  </g>'''
defs = root.find('{http://www.w3.org/2000/svg}defs')
add(defs, half('sealU', port(1142, 65, 'ga', 'pl76') + port(1280, 65, 'ni', 'pl72'))
    + half('sealL', port(1142, 65, 'ga', 'pl75'), '<path id="puddle" d="M985 415 H 1110 V 427 H 1359 V 556 H 985 Z" class="pr" opacity="0"/>'))
add(root.find(".//*[@id='layer-equipment']"), '''
  <g transform="translate(278 742) scale(.18) translate(-743 -632)"><use xlink:href="#sealU"/></g>
  <g transform="translate(278 804) scale(.18 -.18) translate(-743 -632)"><use xlink:href="#sealL"/></g>''')
spin_shaft(root, defs)
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <pattern id="pSpinD" width="26" height="60" patternUnits="userSpaceOnUse"><path d="M0 60 L26 0" stroke="#ffffff" stroke-opacity=".4" stroke-width="6"/></pattern>
  <linearGradient id="gVes" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b939a"/><stop offset=".45" stop-color="#e3e7ea"/><stop offset="1" stop-color="#8b939a"/></linearGradient>
  <linearGradient id="gGlass"><stop offset="0" stop-color="#8fb9d6"/><stop offset=".4" stop-color="#dcedf8"/><stop offset="1" stop-color="#8fb9d6"/></linearGradient>
  <clipPath id="clipVes"><rect x="339" y="1007" width="242" height="46"/></clipPath>
  <clipPath id="clipDet"><rect x="665" y="606" width="860" height="314" rx="6"/></clipPath>
  <clipPath id="clipShaftD"><rect x="240" y="632" width="1560" height="190"/></clipPath>''')

def orifice(x, y):
    return ''.join(f'<rect x="{x + a}" y="{y - 16}" width="7" height="32" rx="2" fill="#9aa1a8" stroke="#5f676e"/>' for a in (-10, 3)) + f'<rect x="{x - 3}" y="{y - 14}" width="6" height="42" fill="#4f5a64"/>'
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
def badge(x, y, t, i):
    return f'<g id="{i}"><rect x="{x}" y="{y}" width="74" height="24" rx="12" fill="#0a86c8"/><text x="{x + 37}" y="{y + 17}" font-size="13.5" font-weight="700" fill="#fff" text-anchor="middle">{t}</text></g>'

OVERLAY = f'''
  <g>
    <rect x="236" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="248" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="243" y="358" width="5" height="42" fill="#4f5a64"/>
    <g fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">{fit(312, 636)}<g class="g76">{fit(356, 636)}</g><g class="g72">{fit(380.5, 636)}</g><g class="g75">{fit(356, 894)}</g><path d="M301 894 H 323 V 901 H 317 V 906 H 307 V 901 H 301 Z"/></g>
    <!-- Plan 76 -->
    <g class="g76">
      {badge(400, 104, 'Plan 76', 'b76')}
      {valve(470, 186, 'valveCd', ' rotate(90) scale(.8)')}
      <path d="M560 140 V 112" stroke="#8a9299" stroke-width="6"/>{gauge(560, 94, 'nd76')}{readout(588, 94, 'ro76')}
      {orifice(800, 140)}{valve(885, 140, 'valveV76')}{check(970, 140, 1)}{arrow(1118, 140)}
    </g>
    <!-- Plan 72 panel -->
    <g class="g72">
      <rect x="560" y="208" width="520" height="130" rx="8" fill="#eceff2" stroke="#b9c2c9" stroke-width="1.5"/>
      <path d="M1120 275 H 560" class="pn" stroke-width="10"/>
      {badge(568, 214, 'Plan 72', 'b72')}
      {valve(1050, 275, 'valveIn')}
      <g id="filter"><rect x="976" y="258" width="36" height="16" rx="3" fill="#c9cfd4" stroke="#4f5a64" stroke-width="1.5"/><rect x="980" y="274" width="28" height="42" rx="6" fill="url(#gGlass)" stroke="#4f5a64" stroke-width="1.5"/><path d="M994 316 V 330" stroke="#8a9299" stroke-width="5"/></g>
      <g id="regul"><rect x="902" y="263" width="36" height="24" rx="4" fill="#4f5a64"/><path d="M908 263 L 913 236 H 927 L 932 263 Z" fill="#6b737b" stroke="#3f474e"/><rect x="911" y="228" width="18" height="9" rx="2" fill="#3f474e"/></g>
      <path d="M868 275 V 252" stroke="#8a9299" stroke-width="5"/>{gauge(868, 240, 'ndN', 15)}
      {orifice(828, 275)}
      <g id="flowm"><rect x="738" y="240" width="30" height="70" rx="4" fill="#fff" stroke="#4f5a64" stroke-width="2"/><path d="M747 247 L 749 303 H 757 L 759 247 Z" fill="#dcedf8" stroke="#8fb9d6"/><path id="float" d="M748 300 h 10 l -5 7 z" fill="#c62f2f"/></g>
      <rect x="640" y="223" width="86" height="30" rx="4" fill="#1c2630"/><text id="roN" class="ro" x="683" y="244" text-anchor="middle">-</text><path d="M683 253 V 270" stroke="#8a9299" stroke-width="5"/><circle id="ledN" cx="753" cy="226" r="6" fill="#3ec46d"/>
      {check(600, 275, -1)}
    </g>
    <!-- Plan 75 -->
    <g class="g75">
      {badge(664, 386, 'Plan 75', 'b75')}
      {valve(356, 926, 'valveD75', ' rotate(90) scale(.8)')}
      <rect x="332" y="1000" width="256" height="60" rx="10" fill="url(#gVes)" stroke="#5f676e" stroke-width="2"/>
      <g clip-path="url(#clipVes)"><rect x="330" y="1000" width="260" height="60" class="ga" opacity=".45"/><rect x="330" y="1000" width="260" height="60" fill="#fff" opacity=".35"/><rect id="liquid" x="330" y="1050" width="260" height="60" class="pr"/></g>
      <rect x="326" y="994" width="9" height="72" rx="2" fill="#7b828a" stroke="#4a525a"/><rect x="585" y="994" width="9" height="72" rx="2" fill="#7b828a" stroke="#4a525a"/>
      <path d="M322 1026 H 328" stroke="#8a9299" stroke-width="7"/><rect x="278" y="1034" width="46" height="32" rx="6" fill="#4f5a64"/><circle id="ledH" cx="289" cy="1050" r="6" fill="#3ec46d"/><text x="309" y="1054" font-size="11" font-weight="700" fill="#fff" text-anchor="middle">LSH</text>
      <path d="M594 1050 H 652" class="pp" stroke-width="8"/>{valve(622, 1050, 'valveDr', ' scale(.8)')}
      <path d="M770 430 V 408" stroke="#8a9299" stroke-width="6"/>{gauge(770, 390, 'nd75')}{readout(798, 390, 'ro75')}
      {orifice(960, 430)}{valve(1040, 430, 'valveV75')}{arrow(1118, 430)}
    </g>
    <!-- enlarged section -->
    <path d="M430 652 L 655 572 M 445 742 L 655 930" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <rect x="655" y="572" width="880" height="358" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipDet)"><g transform="translate(690 606) scale(.57) translate(-285 -104)">
      <rect x="240" y="632" width="1560" height="190" fill="#b3b3b3"/><rect id="detSpin" x="240" y="560" width="1560" height="330" fill="url(#pSpinD)" clip-path="url(#clipShaftD)"/>
      <rect x="437" y="362" width="310" height="270" class="pr"/><rect x="295" y="624" width="150" height="8" class="pr"/>
      <path d="M743 84 Q 715 118 655 137 Q 470 190 372 240 Q 300 290 295 400 V 442 H 389 V 362 H 743 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/>
      <path d="M295 442 H 389 V 362 H 437 V 624 H 295 Z" fill="#b3b3b3" stroke="#5f676e" stroke-width="2"/>
      <use xlink:href="#sealU"/>
      <path d="M240 632 H 1800" stroke="#5f676e" stroke-width="2"/>
    </g></g>
    <g id="leaks"></g>
    <g id="detailCover" style="display:none"><rect x="665" y="606" width="860" height="314" rx="6" fill="#e9eef2"/><text x="1095" y="770" text-anchor="middle" font-size="19" font-weight="600" fill="#5b6875">The section is hidden during the exercise.</text></g>
    <!-- trend -->
    <g><rect x="705" y="956" width="780" height="88" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g>
      <path id="trAl" stroke="#e2412b" stroke-width="1.5" stroke-dasharray="6 5"/><path id="trN" fill="none" stroke="#2e9e57" stroke-width="3"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/><path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
write_page(root, OVERLAY, target, 'API Plans 72, 75 and 76 schematic')
