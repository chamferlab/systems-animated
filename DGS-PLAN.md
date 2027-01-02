# Dry gas seal animations – plan

Source: "Compressor Seal & Systems Training Final - Update - 05-NOV-2025.pptx" (491 slides, 470 MB, kept out of git).
One animation per topic, same look: yellow = clean seal gas, red = process gas, steps on the right, sliders where it helps.
"Dry Gas Seal Auxiliary System" was rebuilt on 2027-01-02: valve chapter and a puzzle to build the gas lines. The old Adobe Animate export is in `originals/`. Levels: primary and secondary lines, separation gas, pressure or flow control, full tandem panel, Gaspac D, find the mistake.

| # | Topic | Slides | Status |
|---|---|---|---|
| 1 | Seal gas control: flow vs differential pressure (`dgs-seal-gas-control`) | 197–208 | first version, to review |
| 2a | Ampliflow piston booster (`ampliflow-piston-booster`) | 276–287 | first version, to review |
| 2b | Ampliflow T-Boost (`ampliflow-tboost`) | 292–299; T-Boost deck 3–18 | rebuilt 2027-01-01 with one impeller, to review |
| 3 | Joule-Thomson effect (`dgs-joule-thomson`) | 193, 258–262, 331, 344–345 | first version, to review |
| 4 | Gaspac L: normal operation, primary and secondary seal failure (`dgs-gaspac-l`) | 219–222, 241, 319–328, 404–407 | first version, to review |

## Next topics

Suggested order, from a read-through of the whole deck (2026-12-30).

| # | Topic | What it shows | Slides | Status |
|---|---|---|---|---|
| 5 | Troubleshooting simulator (gas panel) | Hidden fault in supplies, vents or seal; read the alarms, check, find the cause | 386–407 | first version, to review |
| 6 | Why the gap stays at 3 µm | Opening and closing force curves with a live gap | 56–73 | first version, to review |
| 7 | Double seal (Gaspac D) and its failures (`dgs-gaspac-d`) | Barrier gas flow, P2–P1 trip, failure on either side | 94–96, 228–233, 311–317 | first version, to review |
| 8 | Pressurised standstill (`dgs-standstill`) | Stop, valves close, anti-surge valve opens, settle out, back-up seal gas, restart | 36–38, 270–272 | first version, to review |
| 9 | Separation seals (`dgs-separation-seals`) | Labyrinth, contacting ring, CIRCPAC and CIRCPAC LO: gap, gas use and wear | 108–132 | first version, to review |
| 10 | Contamination and hang-up (`dgs-contamination`) | Liquid, solids and a stuck ring; eight sources and their traces; find-the-source exercise | 329–363 | first version, to review |
| 11 | Cleanpac (`dgs-cleanpac`) | D, F, F Cyclone and DL duplex: droplets through mesh pad, vanes, cyclone, coalescing filter; changeover; which-one exercise | 244–256, 390 | first version, to review |
| 12 | Misalignment and swash (`dgs-misalignment`) | Three causes of a tilted seal; dynamic sealing element flexes, then rubs on every turn; find-the-cause exercise | 364–368 | first version, to review |
| 13 | Low pressure applications (`dgs-low-pressure`) | Pressure order with almost no suction pressure; flare back pressure; labyrinth, process side carbon ring or double seal; which-measure exercise | 374–378 | new layout with instruments, to review |
| 14 | Drypac (`dgs-drypac`) | Heater in section, outlet temperature control, conditioning skid with Cleanpac and Ampliflow, sulfur on the seal faces, standstill and start-up; find-the-fault exercise | 193, 239, 257–262, 348, 387; Sulfur deck 3–8, 14, 16, 18–21 | first version, to review |
| 15 | Genpac (`dgs-genpac`) | Panel with air filters, carbon filters and membranes, inside a membrane, purity and flow, air quality; find-the-fault exercise | 239, 263–268, 304 | first version, to review |
| 16 | Wet seal basics (`wet-seal-basics`) | Turbopac with floating ring, double seal and bushing seal in section; oil film, heat, seal oil system, reverse pressure; find-the-fault exercise | 43–46, 81–84, 411–423, 427–433, 438, 447–455, 470–484 | first version, to review |
| 17 | Reading the trends (`dgs-trends`) | Pressure, flow and DP trends of the gas panel over 24 hours, switched on and off; slow and sudden changes, readings that belong together, odd shapes; find-the-fault exercise | 386–407 | first version, to review |

## Pump seals (Mechanical Seal Fundamentals)

Source: `OneDrive_1_12-31-2026.zip`, four lessons, extra slides and videos. All slide decks are in `ppt_courses/`, which is kept out of git.
Piping plans come first, as decided on 2026-12-31.

| # | Topic | What it shows | Slides | Status |
|---|---|---|---|---|
| P1 | Plan 52 (`plan-52`) | Dual seal with buffer liquid; leakage seen as pressure or level, vent, cooling, comparison with 53A; find-the-fault exercise | Lesson 3: 57–61; lesson 4: 15–20 | first version, to review |
| P2 | Plans 72, 75 and 76 (`plan-72-75-76`) | Buffer gas, liquid collector and vent of a containment seal, on one page; plans can be switched on and off; find-the-fault exercise | Lesson 3: 84–87, 92–99 | first version, to review |
| P3 | Plan 74 (`plan-74`) | Pressurized barrier gas for a dual gas seal, face to face; comparison with 72 and 53A; find-the-fault exercise | Lesson 3: 88–91; lesson 4: 17 | first version, to review |
| P4 | Plans 31 and 41 (`plan-31-41`) | Flush through a cyclone, with or without cooler; cyclone in section; find-the-fault exercise | Lesson 3: 39–42, 47–48 | first version, to review |
| P5 | Plans 62 and 65 (`plan-62-65`) | Quench with steam, water or nitrogen, and leakage detection; plans can be switched on and off; find-the-fault exercise | Lesson 3: 49–55 | first version, to review |
| P6 | Plans 32 and 54 (`plan-32-54`) | Flush and pressurized barrier liquid from an external source, on one page with a switch; find-the-fault exercise | Lesson 3: 43–46, 78–82 | first version, to review |
| P7 | Plan 13 (`plan-13`) | Vertical pump with seal chamber in section; venting, heat, solids; orifice and bushing; port above or below the faces; VS6, VS1, OH3 and VS4; find-the-fault exercise | Lesson 3: 21–24; AE Training vertical pumps (PDF): 5, 13–35, 39–54 | reviewed |
| P8 | Seal cooler (`seal-cooler`) | NX and 682 cooler in section (one tube, or two coils in series or parallel), counter-current and co-current, temperatures along the tube, Q = U × A × ΔT, scale, water flow, venting; find-the-fault exercise | AE Training seal coolers: 3–36; cooler guidelines NX and 682M/682H | first version, to review |
| B1 | Balance and film (`seal-balance`) | Section with adjustable balance diameter; closing and opening force, film pressure, heat, boiling; pressure from inside and seal balanced from both sides; find-the-fault exercise | Balance Ratio deck 1–12; hydraulic balance deck 2–6; lesson 1: 31; lesson 2: 40–42; lesson 4: 21–23 | first version; to be redone later with an SVG from the user |
| B2 | How a mechanical seal is built (`seal-build`) | Seal built part by part; every part can be taken out; leakage ways, what turns, wear; find-the-fault exercise | Lesson 2: 4–39 | first version, to review |
| B3 | Types and arrangements (`seal-types`) | Cartridge or parts, types A/B/C, arrangement 2 (liquid buffer, containment seal), arrangement 3 (three orientations), API 682 code, seal failure; choose-the-seal exercise | Lesson 4: 4–27 | first version, to review |
| – | Face deformation, air in the seal chamber | Basics | Lesson 2, balance deck, vortex video | later |

## Later

Turbopac 368, 375, 378 and 2100 with their limits (425–445), and wet seal damage in detail (472–486). Ampliflow G-Boost (288–291) is not planned: almost obsolete, T-Boost and the pneumatic Ampliflow are the main products.
Not suited: materials, gaskets, repair process (mostly tables and photos).
Overlap: "Dry Gas Seal" (`dgs-gas-film`) already shows lift-off, vibration and hang-up. Topic 6 adds the force balance; topic 10 should link to it.

## Ideas per topic

- **2 Ampliflow:** G-Boost (288–291) is left out for now.

## To confirm in the deck

- Slide 201 shows the reference pressure from the balance line; the API 692 extract on slide 199 says it shall not be taken there. The animation follows API 692.
- Slides 322–323: a secondary seal failure shows as LOW primary vent flow. High secondary vent pressure is only seen when that vent is monitored (slides 327–328). Topic 4.3 should show both.
- T-Boost rating: 350 bar and −20 to 180 °C in the T-Boost deck (used on the page), 320 barg and −40 to 200 °C on slides 295–296, 230 bar in their speaker notes. Weight 700 kg or 500–700 kg.
- `ampliflow-tboost`: shown with one impeller at the user's request. The slides show two stages, and the performance curve (flyer, slide 18: natural gas at 100 barg, 3000 and 3600 rpm) is probably for two stages. Flange positions, the bearing distance and the channel around one impeller are drawn to fit.
- `ampliflow-tboost`: stop value (6 bar), pressure rise of the running compressor (11.5 bar), start-up time, motor load, gas temperatures, number of magnets, curves at other speeds and the five faults are own examples.
- Piston booster cycle rate: maximum 60 cycles per minute on slide 283, but slide 286 mentions timers for 40 to 90. The animation uses 60.
- Slide 261: the example arrow falls about 0.28 °C per bar, close to air (0.26) and well below methane (0.41). The slide does not name the gas behind the dew line.
- Slides 323 and 328: the text says process leakage can enter the secondary seal, but the pressure row still shows P2 < P3. That flow needs P2 > P3, which is what the animation shows.
- Slide 221: alarm 2.5 times and trip 5 to 10 times normal leakage. The animation applies this to the total primary vent flow; the low flow (50 %), P2 (2 barg) and PX (0.1 barg) limits are own examples.
- Slide 37: the recorded stop (50.8 / 62.3 barg, settling at about 53 barg) was read from the chart by eye. The gas volume share of 20 % is calculated from it. Pressure needed for full seal gas flow (3 bar), booster pressure rise (5 bar) and the restart timing in `dgs-standstill` are own examples.
- Slides 124 and 128: the pressure axis says barg but starts at 1.0 with zero consumption. `dgs-separation-seals` reads it as bar absolute (0 to 0.6 barg), which also fits slide 115.
- Slides 115 and 124 disagree on the standstill consumption of the standard carbon ring: about 2 against 6.2 at 0.6 barg, while the running value is 0.9 in both. The animation uses slide 124.
- `dgs-separation-seals`: labyrinth curves are read by eye from slide 115 (standstill above 0.45 barg is extended). Working pressures (0.05 and 0.3 barg), 10 m/s at those pressures, shaft growth of 0.02 mm and the wear of the contacting ring are own examples.
- Slide 353: the title says "Outboard Seal - Upstream", but the text and slides 352 and 354 describe the downstream side. `dgs-contamination` uses downstream.
- Slide 347: the title says "Outboard Seal", but the text and slide 348 describe the inner side of the inboard seal and the primary vent port. The animation shows the powder there.
- `dgs-seal-gas-control`: panel parts (filters, valves, transmitters, orifices) and compressor come from the file `DryGasSeal Aux System_Rev2.fla`, the seals from the Gaspac L page. The differential pressure transmitter with its reference line, the PDIC/FIC controllers and the low select are own additions to that layout.
- `dgs-panel-troubleshooting`: filters, valves, regulators and transmitters come from `DryGasSeal Aux System_Rev2.fla`, the gauges from `StandstillSeal v4.fla`. Check valves and vent symbols are still own simple drawings. Horizontal layout: five lines with thin pipes, a smaller seal and the compressor of `StandstillSeal v4.fla` at the bottom; the order of the lines follows the seal ports, so no gas lines cross.
- `dgs-aux-system`: confirmed by the user on 2027-01-02: the order of the parts (supply: valve, filter, regulator, pressure, flow; vent: pressure, flow, check valve); flow before pressure, and the flow transmitter behind the check valve in the vent, also count as right; a shut-off valve in the primary vent is a mistake. PDIT, pressure or flow control, bypass line and reference line are in the control levels; more parts can follow. Concept first, details step by step later (user). Simplified for now: one seal instead of two (no low select), no valves around the control valve, the filter without drain. Confirmed by the user on 2027-01-02: the secondary and separation lines have the same part order as the primary lines; buffer gas is not optional on the Gaspac D; example values 3.0 barg (secondary seal gas), 0.6 barg (separation gas), 0.05 barg (secondary vent), 4 bar differential. The wrong parts and the explanations of the mistakes are own choices. The cooler and check valves are own simple drawings.
- `dgs-trends`: all trends are simulated with the model and example alarm limits of `dgs-panel-troubleshooting`; no recorded plant data. How fast each fault develops, the unstable regulator, the frozen and the jumping transmitter are own examples. To confirm: does a failing primary seal usually creep up for hours before it jumps?
- `dgs-joule-thomson`: heater from `dgs-drypac`, filter, valve, transmitter and gauge from the `.fla` files, seal from the Gaspac L page. Own additions: the explanation with molecules that attract each other, the dew line shift for heavier or lighter gas (-15 to +20 °C), the cooling in the vent line, and the four Try It cases. The gas buttons change only the slope. The user wants the same dew line for every gas, as an indicator for teaching; the page says so. Real dew lines for a few typical mixtures can be added when the data is there. The fixed 0.276 °C per bar leaves out friction heat between the faces and heat from the seal parts; real coefficients change with pressure and temperature.
- `dgs-standstill`: impellers from `StandstillSeal v4.fla` (five stages instead of three), valves and filters from `DryGasSeal Aux System_Rev2.fla`. Equal pressure steps per stage and the slowed-down rotation are own simplifications.
- `dgs-gaspac-l`: now on the same seal drawing as `dgs-contamination`. The PX chamber, its port and the carbon ring bushing are drawn into it after slides 326 and 327; that drawing does not have them. The wear shown in the close-up follows the damage slider and is an own example.
- `dgs-contamination`: the slides give no numbers for hang-up. Gap of 3 µm as in `dgs-film-stiffness`, alarm at 2.5 and trip at 5 times normal leakage as on slide 221; axial movement, sticking, face temperatures (60 °C clean, wear from 90 °C) and wear rates are own examples, with time shortened. Draining the secondary vent line and protecting its outlet from rain is own advice, not from slide 354.
- Slide 255: Cleanpac DC is given as 350 bar but 3626 psi, which is 250 bar. The page leaves out the design pressure of the DC.
- Slide 255 gives an efficiency for one size per type (D 15 µm, F and DL 0.3 µm, F Cyclone 0.5 and 0.3 µm). All other bars in the `dgs-cleanpac` chart are own examples.
- `dgs-cleanpac`: the slides have no section drawing of the DL, only a photo (slide 254). Its inside, and filling the standby filter before the changeover, are own additions. The coarse and fine layers of the mesh pad were asked for; slide 246 shows a single pad. Alarm at 1 bar pressure drop is an own example.
- `dgs-cleanpac`: the F Cyclone is drawn with a cone that gets narrower downwards, like a Plan 31 cyclone separator, as asked for in the review. The section on slides 250–251 shows a short cone that opens downwards into the lower chamber.
- `dgs-misalignment`: the slides give the causes, the 23 t axial force and the effect, but no other numbers. Assembly error in µm, movement the element can take by flexing (O-ring 20 µm, PTFE lip 10 µm), wear after 12 km of rubbing and the leakage curve are own examples. That the lip seal can flex less than the O-ring is also an own assumption. The cases in "Find the Cause" are own examples.
- `dgs-misalignment`: seal traced from the tandem GASPAC artwork of the other pages; the shaft is drawn thinner, and the nut sits directly behind the seal (no separation seal shown). Thread clearance as a cause was asked for in the review; slide 366 only names a misaligned thread. The clearance values (up to 40 µm) and the factor 1.5 between clearance and ring movement are own examples.
- Slide 376: "0.3 bar" stands next to the valve in the primary vent line without explanation. `dgs-low-pressure` reads it as the pressure that is needed to flow through the check valve to the flare, so P2 = flare pressure + 0.3 bar.
- Slide 376 only says that a check valve cannot avoid pressure equalisation across the primary seal. That nitrogen then flows backwards through the primary seal (P2 > P1) is an own conclusion, from the supply arrangement on slide 211.
- `dgs-low-pressure`: the slides give only the 0.2 to 0.5 bar. Pressure in front of the seal (labyrinth 0.05 bar, carbon ring 0.9 bar at normal flow), nitrogen 0.3 bar above P2, barrier gas 2 barg and the four cases are own examples. The unsteady gap at too low a difference is a simplified picture; slide 370 only names "too low pressure differential" as a cause of failure.
- `dgs-low-pressure`: the process side carbon ring is drawn after the section on slide 377, fitted into the place of the labyrinth in the GASPAC artwork.
- `dgs-low-pressure`: horizontal layout with instruments since 2027-01-02. The instruments in the lines (filters, regulators, nitrogen valve, one transmitter per pressure) and the flare header drawn on the left are own additions; the close-up of the faces was left out.
- `dgs-drypac`: slide 262 shows rods, coiled tube, inlet at the top and outlet at the bottom, but not what fills the space between rods and tube. The page calls it "heater body" and treats it as a heat store. The insulation is an own addition.
- `dgs-drypac`: slide 262 labels the heater inlet "wet gas". With a Cleanpac in front, the page shows the gas there at its dew point, without droplets.
- `dgs-drypac`: skid order (filter, Ampliflow parallel to a check valve, heater) follows the P&ID "Drypac w/ AMPLIFLOW" in `Sulfur_3.pptx`, slide 18. The P&ID has a duplex filter, a closed bypass around the heater, block and vent valves and a relief valve; the page leaves these out. The control valve behind the skid is an own addition.
- `dgs-drypac`: heater power (16 kW), setting (82 °C), warm-up time, flow from the Ampliflow (50 %), dew point change by liquid and the four faults are own examples. Dew line and 0.276 °C per bar are the same as in `dgs-joule-thomson`.
- `dgs-drypac`, sulfur: the curves are read by eye from slide 3 of `Sulfur_3.pptx`; values between the curves are interpolated. Slide 21 says heating up to 120 °C is sufficient. With the example pressures the page agrees for 1 and 3 mg/Nm³, but at 10 and 25 mg/Nm³ it still shows powder at 120 °C.
- `dgs-drypac`, sulfur: layer on the dam and wider gap are from slide 6. How fast the layer grows, how much the gap opens (up to twice) and the leakage (gap to the power of three) are own examples. The layer is drawn on the rotating ring only.
- `dgs-genpac`: the speaker notes of slide 266 explain the membrane in two contradicting ways. The page follows the older text (Revision A.01): oxygen and water pass the fibre wall, nitrogen stays inside, and more flow means less purity. The newer text (nitrogen passes because it is the smallest molecule) is wrong: nitrogen is slightly larger than oxygen.
- `dgs-genpac`: slide 268 notes say that the pressure behind the membranes falls to 1.02 barg at most. In a membrane the nitrogen stays under pressure. The page shows a pressure control valve behind the panel instead and gives no value.
- `dgs-genpac`: three membranes in series are read from the photo on slide 267. The path through the carbon filters (bottom to top) is read from the same photo.
- `dgs-genpac`: ball valve, regulator and transmitters come from `DryGasSeal Aux System_Rev2.fla`, the gauge from `StandstillSeal v4.fla`. Filters, carbon filter and membranes stay own section drawings, to show the way of the gas. Own assumptions: inlet valve and gauge, the order of the outlet instruments (purity, flow, pressure), and how the pressure loss is divided over the filter stages.
- `dgs-genpac`: air pressure (8 barg), membrane values, recovery, effect of water, oil and temperature, filter pressure loss and the five faults are own examples.
- `wet-seal-basics`: slides 418 and 470 call the oil pressure p2, slides 427, 432 and 438 call it p1. The page only says "oil pressure" and "gas pressure".
- `wet-seal-basics`: oil loss of a bushing seal is about 5000 litres per day on slide 447, but 240 on slide 454. The page shows the range 240 to 5000.
- Slide 455: the first row (40–90 mm) gives 20–40 ml/h but 1.0–2.9 litres per day. The litres fit 40–120 ml/h. The page uses the row for 91–130 mm, which is consistent.
- `wet-seal-basics`: heat and oil flow are read by eye from the Turbopac 375 double seal chart (slide 417) for a 120 mm shaft. The page uses them for the single seal too.
- `wet-seal-basics`: the oil channel from the inlet to the faces is drawn open; on slide 418 it is partly hidden behind the drive key. The wavy face (slide 419) is shown in general; slide 442 names it only for the atmospheric side of the Turbopac 2100.
- `wet-seal-basics`: the oil system is simplified after slide 471. Face temperatures, growth of coke and damage, effect of cold oil and all times are own examples. Coke from 150 °C is taken from the temperature limit at the seal (slide 433).
- `plan-52`: the slides give the parts, the 0.9 m (3 ft) level above the shaft and the 18 mm (3/4 in) tubing, but no pressures or alarm values. Seal chamber 8 barg, flare 0.1 barg, pressure alarm 0.7 barg, levels, temperatures, leakage and all times are own examples.
- `plan-52`: the dual seal is traced from lesson 4, slide 18. That section shows no pumping ring; the page adds one on the spring holder of the outer seal. The connections follow lesson 3, slide 58 (outlet at the top, inlet at the bottom).
- `plan-52`: slide 58 of lesson 3 calls item D a temperature indicator. It sits next to the pressure gauge on the block and bleed valve, so the page shows a pressure transmitter there.
- Film thickness: 0.5 µm in lesson 2, slide 42, but "3 µm or less" in the leakage video.
- `plan-72-75-76`: the slides give the components, but no working values. The notes of lesson 3, slide 97 mention an orifice of 0.8 mm; the page gives no bore. Pressure after the regulator (0.5 barg), alarms (0.7 barg, 45 NL/min, 60 %), flows, vapour share and all times are own examples.
- `plan-72-75-76`: the slides (84 and 85) show the flow instruments in a different order and only slide 85 has an orifice and a check valve in the panel. The page follows slide 85.
- `plan-72-75-76`: since 2027-01-02 both seals are built from the parts of the user's drawings, as in `seal-types` (wet inner seal from `QB.svg`, containment seal from `GSL.svg`); run `tools/build_seal_types.py` before `tools/build_plan72.py`. Sleeve and glands are own drawings. The vent, drain and nitrogen connections follow slide 84. The narrow bushing between vent and nitrogen connection is an own reading of slide 85; its short form above the gas seal is confirmed by the user. The check valve in the Plan 76 vent comes from the notes ("flare pressure and NRV").
- `plan-72-75-76`: with Plans 75 and 76 together, both vents are assumed to share the flow equally, so that the alarm works in the same way.
- `plan-74`: the seal is drawn face to face after lesson 4, slide 17 (decided by the user); slide 88 of lesson 3 shows another arrangement. Springs, thrust ring and O-ring behind the stationary rings are not on slide 17 and were added in a simple form.
- `plan-74`: one drawing on slide 88 has a flush line (F) to the seal chamber, the other has none. The page shows none.
- `plan-74`: the legend of slide 88 says "pressure switch (HIGH)". For a barrier gas the page uses a low pressure alarm.
- `plan-74`: the slides give no values. Nitrogen 10 barg, 2 bar above the product, alarms (1 bar difference, 15 NL/min), flows and times are own examples. "Dirty nitrogen", "too much for the panel" and "product pressure rises" are own cases.
- `plan-31-41`: the notes of lesson 3, slide 39 say that the book (page 11) gives a lower value for the weight of the solids; the page follows the slide: at least twice as heavy as the liquid.
- `plan-31-41`: the slides give no pressure difference, flow or efficiency. The normal 6 bar, 10 L/min, the alarms (20 % solids, 100 °C) and the separation curve are own examples. The page gives no minimum pressure difference.
- `plan-31-41`: the readouts for flow and for the temperature of the inlet and solids lines are teaching aids after the note "check temperature at pipe ends"; the slides show an indicator only in the flush line of Plan 41. Vents and drain of the cooler (slide 47) are not drawn.
- `plan-31-41`: the worn cyclone, solids that are too light and pressure that is too low are own cases; the slides name only the clogged cyclone.
- `plan-62-65`: the notes of lesson 3, slide 50 say "quench inlet at 9 o'clock", but the end view on the same slide shows the quench at the top. The page shows it at the top and does not name a clock position. The drain is at 6 o'clock, as on slide 53.
- `plan-62-65`: slides 50 and 51 show the steam trap in different places (in the quench line, or in a separate branch to the drain). The page follows the diagram on slide 50.
- `plan-52`, `plan-32-54`, `plan-62-65`: since 2027-01-02 the seals are built from the parts of the user's `QB.svg`, as in `seal-types` (`seal_parts` in `tools/pump_art.py`; run `tools/build_seal_types.py` first). Own drawings: sleeve, glands and the pumping ring of Plan 52, which now sits on the spring holder of the outer seal behind the set screw and has 7 vanes (confirmed by the user). The outer gland of the dual seal is a little longer than before.
- `plan-62-65`: the single seal is the inner seal of `plan-72-75-76` with a quench chamber and a throttle bushing. Both connections are drawn in the same plane; on slide 50 they are side by side.
- `plan-62-65`: only "0.2 bar or less", "steam for hot oil" and "water for salty water" come from the course. Nitrogen for cold products, the effect of a wrong quench, the normal 0.15 barg, the level alarm at 50 %, flows, condensate and the speed of the deposits are own examples.
- `plan-32-54`: slide 78 shows the barrier liquid of Plan 54 in at the bottom and out at the top; the end view on slide 79 shows both connections at an angle on one side. The page follows slide 78.
- `plan-32-54`: the inside of the external system (tank, pump, fan cooler, back-pressure valve, branches to other pumps) is an own simple layout after the pictures on slides 79 and 80.
- `plan-32-54`: pressures (3 / 4 / 6 barg for Plan 32, 8 barg product and 10 barg barrier for Plan 54), flows of 8 L/min, temperatures, alarms and wear are own examples. The course gives no values for these plans.
- `plan-32-54`: the worn throat bushing (more flow, less pressure), trapped air, and the fault signs in the exercise are own additions. The course names the throat bushing, a closed or plugged line, the wrong liquid, venting, and the failure of the system for all connected pumps.
- `seal-balance`: layout, example size (OD 2.500, BD 2.000, ID 1.800 / 2.060 in), balance 0.75 and 1.12, typical range 0.65 to 0.85, the 150 psi limit and both formulas come from the "Balance Ratio (B)" deck. The film of 0.5 µm, the hair and the pressure profiles come from the other course slides. Spring force, load limits, heat, leakage and boiling are own simplified examples.
- `seal-balance`: the ID balance diameter of 59.1 mm (balance 0.72) is an own example; slide 12 gives the formula but no size. That pressure from inside pushes the O-ring out of a seal with only one step is an own conclusion from slide 12, not stated in the slides.
- `seal-build`: the order of the parts and the layout follow lesson 2, slides 4 to 14. Since 2027-01-02 this page and `seal-types` use the colours of the piping plans instead of the slide colours. Closing forces, leakage, 3.5 mm spring travel, the slipping ring, O-ring wear and the fault cases are own simplified examples.
- `seal-types`: since 2027-01-02 all sections are built from the parts of the user's drawings `QB.svg` and `GSL.svg` by `tools/build_seal_types.py` (the user wrote "QBB layout"; taken as the QB drawing). Gland, sleeve and casing of the dual seals, both bellows, the stationary springs and the middle ring of face to face are own drawings around these parts. GSL is scaled by 1.56, so that its collar screw has the same size as in the QB drawing.
- `seal-types`: decided by the user on 2027-01-02: arrangement 2 is only face to back, with liquid buffer (2CW-CW) or with a containment seal and gas buffer or no buffer. The containment seal is a GSL; the inner seal is a QBQ (2CW-CS) or also a GSL (2NC-CS). Back to back and face to face exist only in arrangement 3. The page shows no seal type names, because other types are possible. Nitrogen enters near the containment seal, the vent or drain is in the middle.
- `seal-types`: the gas barrier seals of arrangement 3 (3NC) stay drawn with QBQ parts for now; the user may bring another layout later. Own examples: 0.2 and 0.1 barg between the seals, 1.5 bar rise when the inner seal fails, a gas seal leaks ten times more than a wet seal.
- `seal-types`: 21 bar for a bellows, 42 and 22 bar, 260 and 400 °C, 22 m/s and 1.03 to 1.72 bar come from the course. The O-ring limit of 176 °C for types A and B is from API 682 and not from the slides; please check.
- `seal-types`: leakage, the 0.5 barg buffer, and all seven services in the exercise are own examples.
- `plan-13`: pumps are redrawn from slide 50 of the vertical pump PDF. VS4 (sump pump) is an own simple drawing. The seals are the user's drawings (2027-01-02): `QB.svg` for VS6, VS1 and OH3, `GSL.svg` for VS4, inlined by `tools/build_plan13.py`. Pump casing below the gland, bushing, the plug in the GSL port and the port below the faces (the same port, moved down) are own additions. In `GSL.svg` the shaft is thinner than the sleeve bore and not in the middle; the page draws it to fit.
- `plan-13`: the orifice of 3 to 6 mm comes from lesson 3, slide 21. Flow is calculated for water and a sharp-edged hole. Pressures, bushing gap, heat of the seal (1.5 kW), flow for the bushing (3 L/min), temperatures and times are own examples.
- `plan-13`: for the OH3 pump the pressure below the bushing is set to 35 % between suction and discharge; the slides only say "between suction and discharge".
- `plan-13`: the limit for cavitation in the orifice is an own simple rule. Two orifices in a row as a solution, the worn or blocked bushing and the washed out orifice are own additions; the slides name the clogged orifice, low chamber pressure and cavitation.
- `plan-13`: slide 52 says Plan 11 "may not be used" on VS1, VS2, VS3, VS6 and VS7; the page explains it with the missing pressure difference.
- `plan-13`: confirmed by the user on 2027-01-01: the VS4 drawing, two orifices in a row (for high pressure), and the OH3 pressure below the bushing.
- `seal-cooler`: confirmed by the user on 2027-01-02: NX has one tube, the product enters on the left and the water fills the shell; 682 has an inner and an outer coil, joined outside in series or parallel; 31 L/min is the right minimum flow. Product in the outer turns first follows figure 3 of the NX guideline. Co-current is shown as the same cooler with exchanged water pipes.
- `seal-cooler`, 682: U and head loss are read from figures 16-18 of the guideline. Confirmed by the user on 2027-01-02: in series, with water from bottom to top around both coils, one coil is counter-current and the other co-current; the product enters the outer coil first. Own assumption: the water splits equally over both coils.
- `seal-cooler`: U = 1136 W/m²K for water and 511 for oil (200 and 90 BTU/h ft² °F, NX guideline), surfaces 0.16, 0.33 and 0.54 m², minimum water flow 13, 13 and 31 L/min. Own additions: U changes with product flow to the power 0.3, scale resistance, 30 °C cooling water, product flow with trapped gas 12 % of normal, all temperatures and the five cases.

## Sources per page

Kept here only. The pages and the gallery must not refer to training material.

- `ampliflow-piston-booster`: Compressor Seal & Systems Training, slides 276-287, booster FS4035XX206HF
- `ampliflow-tboost`: "T-Boost Presentation" slides 3-17 and the flyer on slide 18, Compressor Seal & Systems Training, slides 293-299.
- `dgs-cleanpac`: Compressor Seal & Systems Training, slides 243-256; filter changeover: slide 390
- `dgs-contamination`: Compressor Seal & Systems Training, slides 329-363; leakage limits: slide 221
- `dgs-drypac`: Compressor Seal & Systems Training, slides 193, 239, 257-262, 387 Skid order and sulfur: "Contamination with Sulfur", slides 3-8, 14, 16, 18-21
- `dgs-film-stiffness`: Compressor Seal & Systems Training, slides 56-73
- `dgs-gaspac-d`: Compressor Seal & Systems Training, slides 95-96, 229-233, 312-317, 378
- `dgs-gaspac-l`: Compressor Seal & Systems Training, slides 219-222, 241, 319-328, 404-407
- `dgs-genpac`: Compressor Seal & Systems Training, slides 239, 263-268, 304
- `dgs-joule-thomson`: Compressor Seal & Systems Training, slides 193, 240, 258-262, 331, 344, 345
- `dgs-low-pressure`: Compressor Seal & Systems Training, slides 374-378; also 211 and 370
- `dgs-misalignment`: Compressor Seal & Systems Training, slides 364-368
- `dgs-panel-troubleshooting`: Compressor Seal & Systems Training, slides 187, 210-216, 386-407
- `dgs-seal-gas-control`: Compressor Seal & Systems Training, module "Control Methods"
- `dgs-separation-seals`: Compressor Seal & Systems Training, slides 109-132, 213, 215, 217, 357, 387
- `dgs-standstill`: Compressor Seal & Systems Training, slides 36-38, 194, 270-272, 277, 280
- `dgs-trends`: Compressor Seal & Systems Training, slides 386-407 (faults and alarms).
- `plan-13`: pump seal course, lesson 3 slides 21-24; AE Training - Seals and Piping Plans in Vertical Pumps, slides 5, 13-35, 39-54 (pumps traced from slide 50, seal chamber from slide 44).
- `seal-balance`: "Balance Ratio (B)" slides 1-12 (layout, example size, formulas), "Explanation hydraulic balance" slides 2-6, lesson 1 slide 31, lesson 2 slides 40-42 and lesson 4 slides 21-23 of the pump seal course.
- `seal-build`: pump seal course, lesson 2 slides 4-39 (layout and colours from slides 4-13).
- `seal-cooler`: "AE Training - Applications and Calculations for Seals Coolers"; "NX Seal Cooler application guidelines rev D"; "682M/682H Seal Cooler Application Guidelines Rev P3"
- `seal-types`: pump seal course, lesson 4 slides 4-27 (sections traced from slides 9, 11, 13, 17, 22 and 26).
- `wet-seal-basics`: Compressor Seal & Systems Training, slides 43-46, 81-84, 411-423, 427-433, 438, 447-455, 470-484
