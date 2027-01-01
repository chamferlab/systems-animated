"""Build the drawing for Plans 62 and 65 and inline it into animations/plan-62-65.html.

usage: python3 tools/build_plan62.py [source.svg] [target.html]
Pump, seal parts and valves come from tools/pump_art.py. The single seal has a quench chamber and a throttle
bushing on the air side; the piping follows lesson 3, slides 50 and 53 of the course.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import sys
from pump_art import HERE, RING, SRC, add, flexible, load_pump, spin_shaft, valve, write_page

src = sys.argv[1] if len(sys.argv) > 1 else SRC
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-62-65.html'
root = load_pump(src)

# ---- piping: under the equipment, so pipe ends hide behind the casing ----
piping = root.find(".//*[@id='layer-piping']")
for c in list(piping): piping.remove(c)
add(piping, '''
  <path d="M176 440 V 116" class="pp" stroke-width="16"/>
  <path d="M176 372 H 296 Q 312 372 312 388 V 656" class="pp" stroke-width="10"/>
  <g class="g62"><path d="M1120 140 H 378 Q 362 140 362 156 V 656" class="pq" stroke-width="10"/></g>
  <path d="M362 890 V 1024 Q 362 1040 378 1040 H 900" class="pd" stroke-width="10"/>
  <g class="g65"><path d="M640 1040 V 990" class="pd" stroke-width="10"/><path d="M676 912 H 774 Q 790 912 790 928 V 1040" class="pd" stroke-width="8"/></g>
''')
add(root.find(".//*[@id='layer-fluids']"), '''
  <rect x="186" y="694" width="94" height="49" class="pr"/><rect x="186" y="803" width="94" height="49" class="pr"/>''')

# ---- the seal ----
def half(i, plug, extra=''):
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
defs = root.find('{http://www.w3.org/2000/svg}defs')
DEP = '<path class="dep" d=""/>'
add(defs, half('sealU', 'pl62', DEP) + half('sealL', 'plD', '<path class="pool" d=""/>' + DEP))
add(root.find(".//*[@id='layer-equipment']"), '''
  <g transform="translate(278 742) scale(.18) translate(-743 -632)"><use xlink:href="#sealU"/></g>
  <g transform="translate(278 804) scale(.18 -.18) translate(-743 -632)"><use xlink:href="#sealL"/></g>''')
spin_shaft(root, defs)
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <linearGradient id="gVes"><stop offset="0" stop-color="#8b939a"/><stop offset=".45" stop-color="#e3e7ea"/><stop offset="1" stop-color="#8b939a"/></linearGradient>
  <clipPath id="clipDet"><rect x="650" y="226" width="480" height="614" rx="6"/></clipPath>
  <clipPath id="clipShaftD"><rect x="650" y="505.6" width="480" height="54.4"/></clipPath>
  <clipPath id="clipVes"><rect x="612" y="898" width="56" height="88" rx="6"/></clipPath>
  <clipPath id="clipFace"><rect x="1180" y="630" width="345" height="170" rx="6"/></clipPath>''')

def orifice(x, y):
    return ''.join(f'<rect x="{x + a}" y="{y - 16}" width="7" height="32" rx="2" fill="#9aa1a8" stroke="#5f676e"/>' for a in (-10, 3)) + f'<rect x="{x - 3}" y="{y - 26}" width="6" height="40" fill="#4f5a64"/>'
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
def badge(x, y, t):
    return f'<rect x="{x}" y="{y}" width="74" height="24" rx="12" fill="#0a86c8"/><text x="{x + 37}" y="{y + 17}" font-size="13.5" font-weight="700" fill="#fff" text-anchor="middle">{t}</text>'

OVERLAY = f'''
  <g>
    <rect x="236" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="248" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="243" y="358" width="5" height="42" fill="#4f5a64"/>
    <g fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">{fit(312, 636)}<g class="g62">{fit(362, 636)}</g>{fit(362, 894)}<path d="M301 894 H 323 V 901 H 317 V 906 H 307 V 901 H 301 Z"/></g>
    <!-- Plan 62 -->
    <g class="g62">
      {badge(396, 104, 'Plan 62')}
      <path d="M560 140 V 112" stroke="#8a9299" stroke-width="6"/>{gauge(560, 94, 'ndQ')}<rect x="588" y="78" width="122" height="32" rx="4" fill="#1c2630"/><text id="roQ" class="ro" x="649" y="100" text-anchor="middle">-</text>
      <g id="trap"><rect x="782" y="129" width="46" height="22" rx="3" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/><path d="M798 151 L 780 174 L 794 184 L 816 151 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/></g>
      {valve(915, 140, 'valveQ')}{check(1030, 140, -1)}
    </g>
    <!-- Plan 65 -->
    <g class="g65">
      {badge(524, 1000, 'Plan 65')}
      {valve(440, 1040, 'valveB')}
      <rect x="606" y="892" width="68" height="100" rx="12" fill="url(#gVes)" stroke="#5f676e" stroke-width="2"/>
      <g clip-path="url(#clipVes)"><rect x="612" y="898" width="56" height="88" fill="#f4f9fc"/><rect id="liquid" x="612" y="980" width="56" height="90" class="qd"/></g><path d="M606 912 V 904 Q 606 892 618 892 H 662 Q 674 892 674 904 V 912 Z" fill="#7b828a" stroke="#4a525a"/>
      <path d="M632 992 H 648 V 998 H 632 Z" fill="#7b828a"/>
      <path d="M640 892 V 878" stroke="#8a9299" stroke-width="7"/><rect x="600" y="858" width="80" height="24" rx="6" fill="#4f5a64"/><circle id="ledH" cx="612" cy="870" r="6" fill="#3ec46d"/><text x="624" y="875" font-size="11.5" font-weight="700" fill="#fff">LSH</text>
      <rect x="692" y="862" width="76" height="28" rx="4" fill="#1c2630"/><text id="roL" class="ro sm" x="730" y="882" text-anchor="middle">-</text>
      {orifice(735, 1040)}
    </g>
    {valve(840, 1040, 'valveE')}<path d="M900 1028 L 920 1040 L 900 1052 Z" fill="#aab3ba"/>
    <!-- enlarged section, both halves -->
    <path d="M426 652 L 640 200" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <rect x="640" y="196" width="500" height="654" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipDet)">
      <rect x="650" y="505" width="480" height="56" fill="#b3b3b3"/><rect id="detSpin" x="650" y="440" width="480" height="200" fill="url(#pSpin)" clip-path="url(#clipShaftD)"/>
      <g transform="translate(650 226) scale(.58) translate(-690 -150)"><rect x="437" y="362" width="310" height="270" class="pr"/><path d="M437 84 H 743 V 362 H 437 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/><use xlink:href="#sealU"/></g>
      <g transform="translate(650 839.6) scale(.58 -.58) translate(-690 -150)"><rect x="437" y="362" width="310" height="270" class="pr"/><path d="M437 84 H 743 V 362 H 437 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/><use xlink:href="#sealL"/></g>
      <path d="M650 505.6 H 1130 M 650 560 H 1130" stroke="#5f676e" stroke-width="2"/>
    </g>
    <g id="leaks"></g>
    <!-- air side of the faces -->
    <g id="facePanel"><rect x="1170" y="600" width="365" height="208" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
      <g clip-path="url(#clipFace)"><rect x="1180" y="630" width="345" height="70" class="pr"/><rect x="1180" y="730" width="345" height="70" class="qc"/><rect x="1180" y="782" width="345" height="20" class="slv"/>
        <path d="M1210 645 H 1300 V 660 H 1349 V 744 H 1300 V 757 H 1210 Z" class="rot"/><path id="ringS" d="M1494 645 H 1400 V 660 H 1355 V 744 H 1400 V 757 H 1494 Z" class="sta"/><rect x="1349" y="655" width="6" height="84" class="pr"/>
        <path id="crust" d=""/></g></g>
    <g id="detailCover" style="display:none"><rect x="650" y="226" width="480" height="614" rx="6" fill="#e9eef2"/><rect x="1180" y="630" width="345" height="170" rx="6" fill="#e9eef2"/>
      <g font-size="17" font-weight="600" fill="#5b6875" text-anchor="middle"><text x="890" y="536">Hidden during the exercise</text><text x="1352" y="720">Hidden during the exercise</text></g></g>
    <!-- trend -->
    <g><rect x="1205" y="862" width="290" height="178" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g><path id="trAl" stroke="#0a86c8" stroke-width="1.5" stroke-dasharray="6 5"/>
      <path id="trN" fill="none" stroke="#7a5230" stroke-width="3"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/><path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
write_page(root, OVERLAY, target, 'API Plans 62 and 65 schematic')
