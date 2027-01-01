"""Build the drawing for Plans 32 and 54 and inline it into animations/plan-32-54.html.

usage: python3 tools/build_plan32.py [source.svg] [target.html]
Pump, seals and valves come from tools/pump_art.py. One pump, two arrangements: everything in class g32 (single seal
with flush from outside) or g54 (dual seal with an external barrier liquid system) is hidden for the other plan.
The piping follows lesson 3, slides 43-45 and 78-80 of the course.
Replaces everything between <!--SVG-START--> and <!--SVG-END--> in the target.
"""
import sys
from pump_art import HERE, SRC, add, dual_seal, load_pump, single_half, spin_shaft, valve, write_page

src = sys.argv[1] if len(sys.argv) > 1 else SRC
target = sys.argv[2] if len(sys.argv) > 2 else HERE + '/../animations/plan-32-54.html'
root = load_pump(src)

# ---- piping: under the equipment, so pipe ends hide behind the casing ----
piping = root.find(".//*[@id='layer-piping']")
for c in list(piping): piping.remove(c)
add(piping, '''
  <path d="M176 440 V 116" class="pp" stroke-width="16"/>
  <g class="g32"><path d="M1120 190 H 328 Q 312 190 312 206 V 656" class="pf" stroke-width="10"/></g>
  <g class="g54">
    <path d="M176 372 H 296 Q 312 372 312 388 V 656" class="pp" stroke-width="10"/>
    <path d="M376 656 V 166 Q 376 150 392 150 H 1034 Q 1050 150 1050 166 V 270" class="ph" stroke-width="14"/>
    <path d="M1050 400 V 454 Q 1050 470 1034 470 H 642 Q 626 470 626 486 V 974 Q 626 990 610 990 H 392 Q 376 990 376 974 V 890" class="pc" stroke-width="14"/>
    <path d="M716 470 V 412" class="pc" stroke-width="8"/><path d="M716 150 V 208" class="ph" stroke-width="8"/></g>
''')
add(root.find(".//*[@id='layer-fluids']"), '''
  <rect x="186" y="694" width="94" height="158" class="pr"/><rect x="202" y="694" width="78" height="158" class="sc"/>''')

# ---- the seals ----
defs = root.find('{http://www.w3.org/2000/svg}defs')
# the single seal of Plans 62/65: flush liquid (sc) instead of product, air in the quench chamber, Q and D ports plugged
single = single_half('seal32', 'pl').replace('class="pr"', 'class="sc"').replace('class="qc"', 'class="air"').replace('class="qd"', 'class="port"')
add(defs, single + dual_seal(vanes=False))
top, bot = ('translate(278 742) scale(.18) translate(-743 -632)', 'translate(278 804) scale(.18 -.18) translate(-743 -632)')
add(root.find(".//*[@id='layer-equipment']"), ''.join(
    f'<g class="{g}"><g transform="{top}"><use xlink:href="#{i}"/></g><g transform="{bot}"><use xlink:href="#{i}"/></g></g>' for g, i in (('g32', 'seal32'), ('g54', 'dual'))))
spin_shaft(root, defs)
add(defs, '''
  <pattern id="pSpin" width="14" height="30" patternUnits="userSpaceOnUse"><path d="M0 30 L14 0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/></pattern>
  <pattern id="pSpinD" width="26" height="60" patternUnits="userSpaceOnUse"><path d="M0 60 L26 0" stroke="#ffffff" stroke-opacity=".4" stroke-width="6"/></pattern>
  <linearGradient id="gGlass"><stop offset="0" stop-color="#8fb9d6"/><stop offset=".4" stop-color="#dcedf8"/><stop offset="1" stop-color="#8fb9d6"/></linearGradient>
  <clipPath id="clipTank"><rect x="986" y="266" width="128" height="134" rx="4"/></clipPath>
  <clipPath id="clipDet"><rect x="665" y="606" width="860" height="314" rx="6"/></clipPath>
  <clipPath id="clipShaftD"><rect x="240" y="632" width="1560" height="190"/></clipPath>''')

def check(x, y, to):   # check valve, flow in direction "to" (+1 right, -1 left)
    return (f'<g transform="translate({x} {y}) scale({to} 1)"><rect x="-16" y="-12" width="32" height="24" rx="4" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/>'
            '<path d="M-8 -7 V 7 L 7 0 Z M 8 -7 V 7" fill="#4f5a64" stroke="#4f5a64" stroke-width="2.5"/></g>')
def gauge(x, y, i, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#8a9299" stroke-width="4.5"/><g id="{i}"><path d="M{x} {y} V {y - r + 6}" stroke="#1c2630" stroke-width="3" stroke-linecap="round"/></g>'
            f'<circle cx="{x}" cy="{y}" r="2.8" fill="#1c2630"/>')
def readout(x, y, i, w=100, c=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="#1c2630"/><text id="{i}" class="ro{c}" x="{x + w / 2}" y="{y + 21}" text-anchor="middle">-</text>'
stem = lambda x, a, b: f'<path d="M{x} {a} V {b}" stroke="#8a9299" stroke-width="5"/>'
fit = lambda x, y: f'<rect x="{x - 10}" y="{y}" width="20" height="16" rx="2"/>'
def flowmeter(x, y, i):
    return (f'<rect x="{x - 15}" y="{y - 35}" width="30" height="70" rx="4" fill="#fff" stroke="#4f5a64" stroke-width="2"/><path d="M{x - 6} {y - 28} L {x - 4} {y + 28} H {x + 4} L {x + 6} {y - 28} Z" fill="#dcedf8" stroke="#8fb9d6"/>'
            f'<path id="{i}" d="M{x - 5} {y + 25} h 10 l -5 7 z" fill="#c62f2f"/>')
tip = lambda x, y, a: f'<path d="M-7 0 L 0 -14 L 7 0 Z" fill="#aab3ba" transform="translate({x} {y}) rotate({a})"/>'

OVERLAY = f'''
  <g>
    <!-- Plan 32 -->
    <g class="g32">
      <g fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">{fit(312, 636)}<path d="M301 894 H 323 V 901 H 317 V 906 H 307 V 901 H 301 Z"/><path d="M351 894 H 373 V 901 H 367 V 906 H 357 V 901 H 351 Z"/><path d="M351 652 H 373 V 645 H 367 V 640 H 357 V 645 H 351 Z"/></g>
      {valve(1070, 190, 'valveS')}{check(990, 190, -1)}
      <g id="strainer"><rect x="890" y="179" width="46" height="22" rx="3" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/><path d="M906 201 L 888 226 L 902 236 L 924 201 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/><path id="dirtS" d="M908 205 L 892 226 L 901 232 L 918 205 Z" fill="#8a5a1c" opacity="0"/></g>
      {flowmeter(810, 190, 'floatF')}{readout(756, 112, 'roF', 108, ' sm')}{valve(690, 190, 'valveC')}
      {stem(590, 130, 186)}{gauge(590, 120, 'ndC')}{readout(520, 212, 'roC', 112)}
      {stem(440, 142, 186)}{readout(396, 112, 'roT', 88)}<circle cx="440" cy="190" r="6" fill="#4f5a64"/>
      <!-- pressure steps -->
      <g id="steps"><rect x="470" y="296" width="680" height="258" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
        <text x="486" y="320" font-size="14" font-weight="600" fill="#5b6875">PRESSURE FROM THE SUPPLY TO THE PUMP</text>
        <path d="M500 518 H 1120" stroke="#8a9299" stroke-width="2"/>
        <rect id="colP" x="520" width="160" class="pr"/><rect id="colC" x="730" width="160" class="sc"/><rect id="colS" x="940" width="160" class="fl"/>
        <g font-size="16" font-weight="700" fill="#1c2630" text-anchor="middle"><text id="colPt" x="600"/><text id="colCt" x="810"/><text id="colSt" x="1020"/></g>
        <g font-size="14" fill="#5b6875" text-anchor="middle"><text x="600" y="540">pump, behind the impeller</text><text x="810" y="540">seal chamber</text><text x="1020" y="540">clean liquid supply</text></g>
        <g id="arP" transform="translate(705 480)"><path d="M18 -7 H -4 V -15 L -20 0 L -4 15 V 7 H 18 Z"/></g><g id="arS" transform="translate(915 480)"><path d="M18 -7 H -4 V -15 L -20 0 L -4 15 V 7 H 18 Z"/></g></g>
    </g>
    <!-- Plan 54 -->
    <g class="g54">
      <rect x="236" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="248" y="357" width="7" height="30" rx="2" fill="#9aa1a8" stroke="#5f676e"/><rect x="243" y="358" width="5" height="42" fill="#4f5a64"/>
      <g fill="#c9cfd4" stroke="#5f676e" stroke-width="1.5">{fit(312, 636)}{fit(376, 636)}{fit(376, 894)}<path d="M301 894 H 323 V 901 H 317 V 906 H 307 V 901 H 301 Z"/></g>
      <rect x="812" y="96" width="334" height="446" rx="10" fill="none" stroke="#8a9299" stroke-width="2" stroke-dasharray="9 6"/>
      {stem(440, 104, 146)}{gauge(440, 94, 'ndB')}{readout(468, 79, 'roB', 120)}
      {stem(560, 154, 180)}<circle cx="560" cy="150" r="6" fill="#4f5a64"/>{readout(516, 176, 'roTo', 88)}
      <g id="pcv"><path d="M846 140 L 874 160 V 140 L 846 160 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/><path d="M860 150 V 130 M 846 130 Q 860 112 874 130 Z" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2"/></g>
      <rect x="980" y="260" width="140" height="146" rx="8" fill="#8b939a" stroke="#5f676e" stroke-width="2"/>
      <g clip-path="url(#clipTank)"><rect x="986" y="266" width="128" height="134" fill="#f4f7f9"/><rect id="liquid" x="986" y="300" width="128" height="140" class="bt"/></g>
      <rect x="1018" y="322" width="64" height="26" rx="4" fill="#1c2630"/><text id="roL" class="ro sm" x="1050" y="341" text-anchor="middle">-</text>
      <rect x="922" y="372" width="36" height="58" rx="4" fill="#5aa7d6" stroke="#2c6a92" stroke-width="2"/><path d="M929 380 V 420 M 936 380 V 420 M 944 380 V 420 M 951 380 V 420" stroke="#2c6a92" stroke-width="1.5"/><path d="M940 430 V 450" stroke="#4f5a64" stroke-width="6"/>
      <circle cx="940" cy="470" r="24" fill="#c9cfd4" stroke="#4f5a64" stroke-width="2.5"/><g id="rotor"><path d="M940 452 V 488 M 922 470 H 958 M 927 457 L 953 483 M 953 457 L 927 483" stroke="#4f5a64" stroke-width="3"/></g>
      <g id="cooler"><rect x="820" y="442" width="60" height="56" rx="4" fill="#e3e7ea" stroke="#4f5a64" stroke-width="2"/><path d="M828 448 V 492 M 836 448 V 492 M 844 448 V 492 M 852 448 V 492 M 860 448 V 492 M 868 448 V 492" stroke="#8a9299" stroke-width="2"/><path d="M820 470 H 880" class="pc" stroke-width="7"/><g id="fan"><path d="M850 420 Q 836 410 830 420 Q 836 430 850 420 Q 864 430 870 420 Q 864 410 850 420 Z" fill="#5aa7d6" stroke="#2c6a92" stroke-width="1.5"/></g></g>
      {flowmeter(672, 470, 'floatB')}{readout(624, 516, 'roFb', 92, ' sm')}{stem(764, 474, 516)}<circle cx="764" cy="470" r="6" fill="#4f5a64"/>{readout(722, 516, 'roTi', 84)}
      {tip(716, 414, 0)}{tip(716, 190, 0)}
    </g>
    <!-- enlarged section -->
    <path d="M430 652 L 655 572 M 445 742 L 655 930" stroke="#b9c2c9" stroke-width="1.5" stroke-dasharray="6 5"/>
    <rect x="655" y="572" width="880" height="358" rx="12" fill="#f7f9fb" stroke="#cfd7dd" stroke-width="1.5"/>
    <g clip-path="url(#clipDet)"><g transform="translate(690 606) scale(.57) translate(-285 -104)">
      <rect x="240" y="632" width="1560" height="190" fill="#b3b3b3"/><rect id="detSpin" x="240" y="560" width="1560" height="330" fill="url(#pSpinD)" clip-path="url(#clipShaftD)"/>
      <rect x="240" y="442" width="60" height="190" class="pr"/><rect x="437" y="362" width="310" height="270" class="sc"/><rect x="295" y="600" width="145" height="32" class="sc"/>
      <path d="M743 84 Q 715 118 655 137 Q 470 190 372 240 Q 300 290 295 400 V 442 H 389 V 362 H 743 Z" fill="#666" stroke="#4a4a4a" stroke-width="2"/>
      <path d="M295 442 H 389 V 362 H 437 V 560 H 295 Z" fill="#b3b3b3" stroke="#5f676e" stroke-width="2"/><path id="throat" d="M295 560 H 437 V 618 H 295 Z" class="bush"/>
      <g class="g32"><use xlink:href="#seal32"/></g><g class="g54"><use xlink:href="#dual"/></g>
      <path d="M240 632 H 1800" stroke="#5f676e" stroke-width="2"/>
    </g></g>
    <g id="leaks"></g>
    <g id="detailCover" style="display:none"><rect x="665" y="606" width="860" height="314" rx="6" fill="#e9eef2"/><text x="1095" y="770" text-anchor="middle" font-size="19" font-weight="600" fill="#5b6875">The section is hidden during the exercise.</text></g>
    <!-- trend -->
    <g><rect x="705" y="956" width="780" height="88" fill="#fff" stroke="#dfe5ea"/><g id="trGrid"></g>
      <path id="trAl" stroke="#8a9299" stroke-width="1.5" stroke-dasharray="6 5"/><path id="trL" fill="none" stroke="#0a86c8" stroke-width="3"/><path id="trP" fill="none" stroke="#d0321d" stroke-width="3"/></g>
  </g>
  <g id="anim"><g id="chevrons"></g><g id="highlights"></g></g>'''
write_page(root, OVERLAY, target, 'API Plans 32 and 54 schematic')
