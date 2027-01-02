/*
 * ─────────────────────────────────────────────────────────────────────────────
 *  SITE CONTENT — edit this file to change titles, descriptions and categories.
 *
 *  To add a new animation, the easy way:
 *      python3 tools/add_animation.py path/to/export.html --id plan-52 \
 *          --title "Plan 52" --category api682 --summary "One-line summary"
 *  then fill in the text fields of the new entry at the bottom of the list.
 *
 *  Entry fields
 *    id          file name in /animations (without .html) and thumbnail in /thumbs
 *    title       card + page title
 *    subtitle    short line under the title
 *    category    one of the ids in CATEGORIES below
 *    summary     one or two sentences for the card
 *    description paragraphs for the viewer side panel
 *    keyPoints   bullet list ("What to look for")
 *    chapters    sections reachable from the menu inside the animation
 *    howTo       how to interact with this animation
 *    width/height  stage size from Adobe Animate (keeps the right aspect ratio)
 *    tags        free words that the search box also matches
 *    status      optional: "draft" shows a "Work in progress" badge
 * ─────────────────────────────────────────────────────────────────────────────
 */
window.SITE = {
  title: "Seal Systems Animation Library",
  tagline: "Interactive animations of API 682 seal piping plans and dry gas seal systems.",
  contact: { name: "Mohammed Tagzait", email: "mtagzait@flowserve.com" }
};

window.CATEGORIES = [
  { id: "api682", name: "API 682 Piping Plans", blurb: "Barrier and buffer fluid systems for mechanical seals on pumps." },
  { id: "pump", name: "Pump Seals", blurb: "How the mechanical seal of a pump works." },
  { id: "dgs", name: "Dry Gas Seals", blurb: "Gas seal support systems and components for compressors." },
  { id: "wet", name: "Wet Compressor Seals", blurb: "Oil lubricated seals for compressors and their seal oil systems." }
];

window.CATALOG = /*CATALOG-START*/
[
  {
    "id": "plan-11",
    "title": "Plan 11",
    "subtitle": "Flush from pump discharge through an orifice",
    "category": "api682",
    "summary": "A small flow from the pump discharge passes through an orifice and flushes the seal faces. Covers basic function, orifice size and a plugged orifice.",
    "description": [
      "Plan 11 takes a small flow from the pump discharge, through a flow control orifice, into the seal chamber. It cools the seal faces and returns to the pump through the throat bushing.",
      "The orifice and the throat bushing work in series. Together they set the flush flow and the seal chamber pressure, which must stay well above the vapour pressure of the liquid at the seal faces.",
      "This animation is built in SVG and JavaScript. Flow, pressure and temperature follow a simple model with illustrative values, and the orifice bore can be changed with a slider."
    ],
    "keyPoints": [
      "The flush needs no external supply: discharge pressure drives it.",
      "Use an orifice bore of at least 3 mm (1/8 in) to avoid plugging.",
      "Too much flow can erode the seal faces and wastes pump power.",
      "A plugged orifice stops the flush: the faces heat up and the liquid film can flash.",
      "For liquids with solids, consider Plan 31 or Plan 32 instead."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Orifice Size",
      "Plugged Orifice"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters, the (i) icons for component details and the slider to change the orifice bore.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "flush",
      "orifice",
      "pump discharge",
      "recirculation",
      "throat bushing",
      "single seal",
      "vapour pressure",
      "plugging"
    ],
    "added": "2026-12-22"
  },
  {
    "id": "plan-13",
    "title": "Plan 13",
    "subtitle": "From the seal chamber through an orifice back to the pump suction, on a vertical pump",
    "category": "api682",
    "summary": "A small flow vents, cools and cleans the seal chamber of a vertical pump. Change the pump, the orifice, the port and the pressures and see what happens at the seal faces.",
    "description": [
      "On a vertical pump the seal sits at the highest point of the liquid. Gas rises and collects exactly there. Plan 13 takes liquid from the seal chamber through an orifice back to the pump suction and carries gas, heat and solids away.",
      "Compare four vertical pumps, move the port above or below the seal faces, change orifice and pressures, or block the orifice and the bushing. Then find the fault in six cases.",
      "This animation is built in SVG and JavaScript. Flows, temperatures and times are simplified examples, not design data."
    ],
    "keyPoints": [
      "In a vertical pump the seal is at the highest point, where gas collects.",
      "Plan 13 vents the seal chamber all the time while the pump runs.",
      "The port must be above the seal faces.",
      "In most long vertical pumps the seal chamber is close to discharge pressure.",
      "The orifice is normally 3 to 6 mm.",
      "Clogged orifice: no flow, high chamber pressure, hot chamber.",
      "Blocked bushing: low flow and low chamber pressure.",
      "Plan 13 is not used on VS4 and VS5 sump pumps."
    ],
    "chapters": [
      "Overview",
      "The Vertical Pump",
      "How Plan 13 Works",
      "Pressure and Flow",
      "Where Is the Port?",
      "Different Pumps",
      "What Can Go Wrong?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Choose the pump, the port and the orifices beside the drawing. In \"Find the Fault\" compare the values with the normal values and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 13",
      "vertical pump",
      "VS1",
      "VS4",
      "VS6",
      "OH3",
      "orifice",
      "seal chamber",
      "venting",
      "vapour",
      "port",
      "throat bushing",
      "upper bushing",
      "single seal",
      "arrangement 1",
      "flush",
      "cavitation",
      "troubleshooting",
      "exercise"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "plan-21",
    "title": "Plan 21",
    "subtitle": "Cooled flush from pump discharge",
    "category": "api682",
    "summary": "A small flow from the pump discharge passes through an orifice and a seal cooler to the seal faces. Covers basic function, loss of cooling and the choice between Plan 21 and 23.",
    "description": [
      "Plan 21 takes a small flow from the pump discharge, through a flow control orifice and a seal cooler, into the seal chamber. It is a Plan 11 with a cooler added, for liquids that are too hot for the seal or too close to their boiling point.",
      "The flush returns to the pump through the throat bushing, so the cooler has to cool a continuous stream from full pumping temperature. Its heat load is much higher than in a Plan 23 closed loop.",
      "This animation is built in SVG and JavaScript. Temperatures follow a simple model with illustrative values, and the cooler fouling can be changed with a slider."
    ],
    "keyPoints": [
      "Discharge pressure drives the flush: no pumping ring is needed.",
      "The cooler works on fresh hot liquid all the time, so the heat load is high and fouling matters.",
      "A slow rise in flush temperature points to fouling, a fast rise to lost cooling water.",
      "Without cooling, hot liquid is fed straight to the seal faces and the film can flash.",
      "For hot water, Plan 23 is usually preferred."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Loss of Cooling",
      "Plan 21 or 23?"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters, the (i) icons for component details and the slider to foul the cooler.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "flush",
      "cooling",
      "seal cooler",
      "orifice",
      "pump discharge",
      "cooling water",
      "fouling",
      "throat bushing",
      "hot service",
      "Plan 11",
      "Plan 23"
    ],
    "added": "2026-12-22"
  },
  {
    "id": "plan-23",
    "title": "Plan 23",
    "subtitle": "Cooled closed loop with pumping ring",
    "category": "api682",
    "summary": "The pumping ring circulates seal chamber fluid through a seal cooler and back. Covers basic function, venting before start-up and loss of cooling.",
    "description": [
      "Plan 23 cools the fluid in the seal chamber in a closed loop. A pumping ring in the seal circulates it through a seal cooler and back to the seal chamber, while a throat bushing separates the seal chamber from the hot pump casing.",
      "Because only the small seal chamber volume is cooled, and not a continuous stream of pumped product as in Plan 21, the cooler duty is small and pump efficiency is not affected. It is typical for hot water services such as boiler feed water.",
      "This animation is built in SVG and JavaScript. Temperatures follow a simple model with illustrative values, and the fluid colour shows temperature."
    ],
    "keyPoints": [
      "The pumping ring has very little head: the loop needs low resistance and lines sloping up to the cooler.",
      "A loop that hasn't been vented won't circulate. Vent at the high point before start-up.",
      "The temperature difference across the cooler confirms circulation and heat removal.",
      "Watch the margin to boiling: lost cooling water or a fouled cooler lets the seal faces flash and run dry."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Venting",
      "Loss of Cooling"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters, and the (i) icons for component details.",
    "width": 1600,
    "height": 900,
    "tags": [
      "cooling",
      "seal cooler",
      "pumping ring",
      "throat bushing",
      "hot water",
      "boiler feed water",
      "venting",
      "closed loop",
      "Plan 21"
    ],
    "added": "2026-11-01"
  },  {
    "id": "seal-cooler",
    "title": "Seal Cooler",
    "subtitle": "Counter-current and co-current flow",
    "category": "api682",
    "summary": "Look inside a seal cooler and compare counter-current with co-current flow. Change flows, surface and scale, and see what happens to the temperature of the product.",
    "description": [
      "A seal cooler takes heat out of the liquid for the seal. The product flows through a tube, the cooling water fills the shell around it. Exchange the two water pipes, and the same cooler works in co-current instead of counter-current flow.",
      "Switch between the NX cooler with one long tube and the 682 cooler with two separate coils, joined outside in series or in parallel.",
      "The section, a straight tube and the temperature chart always show the same moment. Below them you see the three parts of the heat: how easily it passes (U), the surface (A) and the temperature difference.",
      "This animation is built in SVG and JavaScript. It is a simplified model for teaching, not for sizing a cooler."
    ],
    "keyPoints": [
      "Counter-current: cold water enters where the product leaves. The temperature difference stays useful along the whole tube.",
      "Co-current: a strong start and a weak end. The product cannot get colder than the water outlet.",
      "With plenty of cooling water the two are close together, with little water the difference is large.",
      "682 cooler: coils in series cool better, coils in parallel have a much lower pressure loss.",
      "Scale lowers the heat transfer: product out hotter, cooling water out colder.",
      "Too little water flow makes the water hot and leaves more scale.",
      "In a Plan 23 loop, gas at the highest point stops the flow. Vent before the start."
    ],
    "chapters": [
      "Overview",
      "Inside the Cooler",
      "Counter-current",
      "Co-current",
      "Two Coils: 682",
      "Q = U × A × ΔT",
      "Water and Scale",
      "In the Piping Plan",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Change the flow direction and the cooler at the top, and the conditions with the sliders. In \"Find the Fault\" compare the instruments with the normal values and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "seal cooler",
      "heat exchanger",
      "counter-current",
      "counter-flow",
      "co-current",
      "parallel flow",
      "cooling water",
      "LMTD",
      "NX",
      "682 cooler",
      "series",
      "parallel",
      "heat transfer",
      "fouling",
      "scale",
      "venting",
      "Plan 21",
      "Plan 23",
      "Plan 41"
    ],
    "added": "2027-01-02"
  },

  {
    "id": "plan-31-41",
    "title": "Plans 31 and 41",
    "subtitle": "Flush through a cyclone separator",
    "category": "api682",
    "summary": "A cyclone takes the solids out of the seal flush. Look inside it, see when it works and when it does not, and add the cooler of Plan 41 for hot products.",
    "description": [
      "Plan 31 takes product from the pump discharge through a cyclone separator. Clean liquid goes to the seal, and the solids go back to the pump suction. Plan 41 has a cooler after the cyclone for hot products.",
      "Switch between the two plans, change the weight of the solids and the pressure difference, block a line, wear the cyclone or make the cooler dirty. The cyclone in section, the seal faces, the pipe temperatures and the trend respond together.",
      "This animation is built in SVG and JavaScript. Flows, temperatures, separation and wear are simplified examples, not design data."
    ],
    "keyPoints": [
      "The solids should be at least twice as heavy as the liquid.",
      "The cyclone needs enough pressure difference to spin the liquid.",
      "Clean liquid leaves at the top, solids leave at the bottom and go to the pump suction.",
      "A cold pipe has no flow: check the pipe temperatures to find a blocked line.",
      "Plan 41 cools after the cyclone, so only clean liquid passes the cooler."
    ],
    "chapters": [
      "Overview",
      "Plan 31: the Path",
      "Inside the Cyclone",
      "When It Fails",
      "Plan 41: Hot Product",
      "Which Plan?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Choose the plan and the product in the panel, and use the sliders and buttons to create faults. In \"Find the Fault\" compare solids, flow and pipe temperatures and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 31",
      "Plan 41",
      "cyclone separator",
      "solids",
      "abrasive",
      "sand",
      "flush",
      "seal cooler",
      "suction",
      "discharge",
      "vortex finder",
      "apex",
      "single seal",
      "wear",
      "troubleshooting",
      "exercise",
      "Plan 11",
      "Plan 21",
      "Plan 32"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "plan-32-54",
    "title": "Plans 32 and 54",
    "subtitle": "Clean liquid from an external source",
    "category": "api682",
    "summary": "Two ways to give a seal clean liquid from outside the pump: a flush into the seal chamber of a single seal, or a pressurized barrier liquid between the two seals of a dual seal.",
    "description": [
      "Plan 32 sends clean liquid into the seal chamber. It passes the throat bushing and ends up in the product. Plan 54 uses an external system with tank, pump and cooler that sends barrier liquid through a dual seal and back.",
      "Switch between the two plans, change supply pressure and valve position, damage the seals, block the strainer, wear the throat bushing, or stop the external system. Pressure, flow, temperature, tank level and the seal section respond together.",
      "This animation is built in SVG and JavaScript. Pressures, flows, temperatures and levels are simplified examples, not design data."
    ],
    "keyPoints": [
      "Plan 32: the flow meter is the most important instrument.",
      "Plan 32 needs a throat bushing. All the clean liquid ends up in the product and must fit it.",
      "A worn throat bushing gives more flow but less pressure in the seal chamber.",
      "Plan 54: the barrier pressure must stay above the product pressure.",
      "The seal of Plan 54 has no pumping ring. If the external system stops, flow and pressure are gone for every pump on it."
    ],
    "chapters": [
      "Overview",
      "Why Clean Liquid?",
      "Plan 32: Flush",
      "Plan 32: Problems",
      "Plan 54: Barrier",
      "Plan 54: Problems",
      "Plan 32 or 54?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Switch between Plan 32 and Plan 54 in the panel, and use the sliders and buttons to create faults. In \"Find the Fault\" read the instruments and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 32",
      "Plan 54",
      "flush",
      "external source",
      "clean liquid",
      "throat bushing",
      "strainer",
      "flow meter",
      "single seal",
      "dual seal",
      "barrier liquid",
      "pressurized",
      "external system",
      "tank",
      "cooler",
      "dilution",
      "solids",
      "troubleshooting",
      "exercise"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "plan-52",
    "title": "Plan 52",
    "subtitle": "Unpressurized buffer liquid between two seals",
    "category": "api682",
    "summary": "Dual seal with a buffer liquid at almost no pressure. See where the leakage goes, why pressure or level gives the alarm, and what a closed vent, lost cooling or gas in the loop does.",
    "description": [
      "Plan 52 supports a dual unpressurized (arrangement 2) seal. A pumping ring moves clean buffer liquid between the two seals and an external reservoir with a cooling coil. The reservoir is open to the flare or a vapour recovery system, so the buffer pressure stays lower than the pressure in the pump.",
      "The small leakage of the inner seal goes into the buffer liquid. Product that turns to vapour leaves through an orifice in the vent line; more leakage raises the pressure. Product that stays liquid raises the level. The outer seal is the back-up.",
      "This animation is built in SVG and JavaScript. Pressures, alarms, temperatures and times are simplified examples, not design data."
    ],
    "keyPoints": [
      "Buffer pressure is lower than pump pressure: product leaks into the buffer liquid, not the other way round.",
      "High pressure or high level points to the inner seal, low level to the outer seal.",
      "A closed vent also raises the pressure, even with a good seal.",
      "Lines must rise all the way to the reservoir, so gas can escape and thermosyphon works.",
      "If product leakage is not acceptable, use a pressurized plan such as Plan 53A."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Inner Seal Leaks",
      "Outer Seal Leaks",
      "Vent and Cooling",
      "Plan 52 or 53A?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Damage the seals with the sliders, and stop the pump, the vent or the cooling water with the buttons. In \"Find the Fault\" compare the readings and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "buffer",
      "reservoir",
      "arrangement 2",
      "dual unpressurized",
      "pumping ring",
      "cooling coil",
      "vent",
      "flare",
      "orifice",
      "level switch",
      "thermosyphon",
      "leakage",
      "troubleshooting",
      "exercise",
      "Plan 53A"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "plan-53a",
    "title": "Plan 53A",
    "subtitle": "Pressurized reservoir, gas-blanketed barrier fluid",
    "category": "api682",
    "summary": "Dual pressurized seal with a barrier fluid reservoir pressurized directly by nitrogen. Circulation by the seal's pumping ring.",
    "description": [
      "Plan 53A supplies a dual pressurized (arrangement 3) seal with a clean barrier fluid from an external reservoir. The reservoir is pressurized by a regulated gas supply, normally nitrogen, so that the barrier pressure stays above the seal chamber pressure and any leakage across the inner seal goes from the barrier side into the process, not the other way round.",
      "The barrier fluid is circulated by an internal pumping ring in the seal: it leaves the seal warm, flows up to the reservoir and returns to the seal. Because the gas is in direct contact with the barrier fluid, gas absorption limits how high this plan can be pressurized."
    ],
    "keyPoints": [
      "Barrier pressure is set above seal chamber pressure (API 682 calls for a margin of at least 1.4 bar / 20 psi).",
      "Direct gas contact means gas can dissolve into the barrier fluid at high pressure - the main limitation of 53A.",
      "Reservoir level is the leakage indicator: a falling level means the seals are consuming barrier fluid.",
      "Watch the circulation direction and the temperature difference between the seal outlet and return lines."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Normal Refill"
    ],
    "howTo": "Click to start, then click the (i) icons to learn about each component. Use the menu on the right to switch chapters.",
    "width": 1600,
    "height": 800,
    "tags": [
      "barrier",
      "reservoir",
      "nitrogen",
      "arrangement 3",
      "dual pressurized"
    ]
  },
  {
    "id": "plan-53b",
    "title": "Plan 53B",
    "subtitle": "Bladder accumulator, closed barrier loop",
    "category": "api682",
    "summary": "Barrier fluid pressurized through a bladder accumulator, circulated by the pumping ring through a cooler. Covers normal operation, refill, failure modes and ambient effects.",
    "description": [
      "Plan 53B pressurizes the barrier fluid of a dual pressurized seal through a bladder accumulator. The nitrogen pre-charge is separated from the barrier fluid by the bladder, so there is no gas absorption and the plan can run at much higher pressures than Plan 53A.",
      "The barrier fluid circulates in a closed loop: the pumping ring drives it from the seal through an air- or water-cooled heat exchanger and back. As the seals consume barrier fluid the accumulator volume and pressure drop until a refill is required, typically with a hand pump or refill trolley.",
      "This interactive also shows what happens when a refill is missed, when the loop is not vented properly, and how ambient temperature changes the system pressure."
    ],
    "keyPoints": [
      "Pressure falls as barrier fluid is consumed - the pressure transmitter is the leakage indicator.",
      "The accumulator pressure also changes with temperature, which is why alarm set-points must account for ambient conditions.",
      "Venting the loop at commissioning is critical: trapped gas stops pumping-ring circulation and overheats the seal.",
      "The refill (hand pump / trolley) restores volume and pressure without opening the loop."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "Normal Refill",
      "Trolley!",
      "Failure to Refill",
      "Failure to Vent",
      "Ambient Influence"
    ],
    "howTo": "Click to start, then click the (i) icons to learn about each component. Use the menu on the right to switch chapters.",
    "width": 1600,
    "height": 800,
    "tags": [
      "barrier",
      "accumulator",
      "bladder",
      "nitrogen",
      "cooler",
      "refill",
      "arrangement 3"
    ]
  },
  {
    "id": "plan-53b-sequence",
    "title": "Plan 53B Commissioning Sequence",
    "subtitle": "Bladder accumulator, step by step",
    "category": "api682",
    "summary": "The accumulator from delivery to operation: empty, nitrogen pre-charge, barrier fill and pressurization, with nitrogen and barrier pressures shown at each stage.",
    "description": [
      "A close-up of the Plan 53B bladder accumulator through the commissioning stages. It starts with the accumulator as supplied (no nitrogen, no barrier fluid), then shows how the bladder responds as it is pre-charged and as barrier fluid is pumped in.",
      "Each stage lists the nitrogen pre-charge pressure and the barrier pressure, so you can follow how the gas volume and fluid volume relate to the gauge readings."
    ],
    "keyPoints": [
      "Pre-charge is set with the barrier side empty - the bladder fills the shell.",
      "Pumping in barrier fluid compresses the bladder; the gauge pressure rises as the gas volume shrinks.",
      "The anti-extrusion valve at the bottom stops the bladder being pushed into the outlet."
    ],
    "chapters": [
      "Empty",
      "Pre-charge",
      "Fill",
      "Pressurized"
    ],
    "howTo": "Use the rewind, pause and play buttons at the bottom right of the animation to step through the stages.",
    "width": 1300,
    "height": 820,
    "tags": [
      "accumulator",
      "bladder",
      "pre-charge",
      "commissioning",
      "nitrogen"
    ]
  },
  {
    "id": "plan-53b-sizing",
    "title": "Plan 53B Sizing",
    "subtitle": "Pressure vs. liquid volume, alarm strategies",
    "category": "api682",
    "summary": "Builds the pressure / liquid-volume curve of a bladder accumulator and compares fixed and floating alarm strategies with fixed or variable refill.",
    "description": [
      "This animation builds the accumulator's pressure versus liquid volume curve step by step. Liquid volume is obtained by subtracting the nitrogen volume from the accumulator's total size, so the curve follows directly from the gas law applied to the pre-charge.",
      "It then compares alarm and refill strategies: a fixed alarm per API 682 with variable or fixed refill, a fixed alarm per FAEP, and a floating (temperature-compensated) alarm per API 682."
    ],
    "keyPoints": [
      "The pressure-volume curve is set by the nitrogen pre-charge and accumulator size.",
      "Ambient temperature shifts the whole curve - a fixed alarm can trip on a cold night or be missed on a hot day.",
      "A floating alarm follows temperature so the usable volume between refills stays consistent."
    ],
    "chapters": [
      "Fixed Alarm API 682 - Variable Refill",
      "Fixed Alarm API 682 - Fixed Refill",
      "Fixed Alarm FAEP - Variable Refill",
      "Fixed Alarm FAEP - Fixed Refill",
      "Floating Alarm API 682"
    ],
    "howTo": "Use the play and rewind buttons under the graph, and the menu on the right to pick a scenario.",
    "width": 1920,
    "height": 1080,
    "tags": [
      "accumulator",
      "sizing",
      "alarm",
      "temperature",
      "ambient",
      "refill"
    ]
  },
  {
    "id": "plan-53c",
    "title": "Plan 53C",
    "subtitle": "Piston accumulator, referenced to seal chamber",
    "category": "api682",
    "summary": "Barrier pressure generated by a differential-area piston accumulator that tracks seal chamber pressure, with cooler, circulation and level indication.",
    "description": [
      "Plan 53C pressurizes the barrier fluid with a piston accumulator. A reference line from the seal chamber acts on one side of a differential-area piston, so the barrier pressure follows the seal chamber pressure at a fixed ratio above it - no separate gas supply is needed.",
      "The barrier fluid is circulated through a cooler and back to the seal. The accumulator position (level) shows barrier fluid consumption, and the system is topped up with a hand pump."
    ],
    "keyPoints": [
      "Barrier pressure tracks seal chamber pressure automatically through the piston area ratio.",
      "The reference line (red) carries process pressure - it is a key element to understand.",
      "Accumulator level indicates barrier fluid consumption; the hand pump refills it.",
      "Look at the API 682 cooler chapter for how heat is removed from the loop."
    ],
    "chapters": [
      "Overview",
      "Basic Function",
      "API 682 Cooler"
    ],
    "howTo": "Click the (i) icons and magnifier icons for details. Use the menu on the right and the play button to move through chapters.",
    "width": 1920,
    "height": 1080,
    "tags": [
      "barrier",
      "piston accumulator",
      "reference line",
      "cooler",
      "arrangement 3"
    ]
  },
  {
    "id": "plan-62-65",
    "title": "Plans 62 and 65",
    "subtitle": "Quench and leakage detection",
    "category": "api682",
    "summary": "What happens on the atmospheric side of a single seal. See how a quench stops coke, crystals and ice, and how an overflow chamber gives an alarm when the seal leaks.",
    "description": [
      "Plan 62 brings steam, water or nitrogen at very low pressure to the atmospheric side of a seal, so that the small leakage cannot harden, crystallize or freeze. Plan 65 leads the leakage through an overflow chamber with a level switch and an orifice, and gives an alarm when too much liquid comes.",
      "Switch each plan on or off, choose the product and the quench, damage the seal, change the quench pressure, or block a line. The section, the seal faces, the chamber and the trend respond together.",
      "This animation is built in SVG and JavaScript. Pressures, flows, levels and the growth of deposits are simplified examples, not design data."
    ],
    "keyPoints": [
      "Choose the quench for the product: steam for hot oil, water for salt, dry nitrogen for cold products.",
      "The quench pressure is very low: 0.2 bar or less.",
      "A closed quench does not stop the seal at once, but deposits begin to grow.",
      "Plan 65: a high level means that the seal leaks, or that the orifice is blocked.",
      "An empty chamber can also mean a blocked drain line."
    ],
    "chapters": [
      "Overview",
      "Why the Atmospheric Side?",
      "Plan 62: Quench",
      "Quench Problems",
      "Plan 65: Detection",
      "Together",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Switch the plans, the quench and the product in the panel, and use the sliders and buttons to create faults. In \"Find the Fault\" compare pressure and level and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 62",
      "Plan 65",
      "quench",
      "steam",
      "water",
      "nitrogen",
      "coke",
      "coking",
      "crystals",
      "caustic",
      "icing",
      "throttle bushing",
      "steam trap",
      "overflow chamber",
      "level switch",
      "leakage detection",
      "single seal",
      "drain",
      "troubleshooting",
      "exercise",
      "Plan 75"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "plan-72-75-76",
    "title": "Plans 72, 75 and 76",
    "subtitle": "Containment seal with buffer gas, collector and vent",
    "category": "api682",
    "summary": "A dry-running containment seal behind the liquid seal. See how nitrogen sweeps the leakage, how vapour goes to the flare and liquid to a collector, and what pressure, flow and level tell you.",
    "description": [
      "A containment seal is the dry-running back-up behind the liquid seal of a pump (arrangement 2). Plan 76 takes vapour leakage through an orifice to the flare, Plan 75 collects liquid leakage in a vessel below the seal, and Plan 72 supplies clean nitrogen as buffer gas.",
      "Switch each plan on or off, choose a product that turns to vapour or stays liquid, damage either seal, and stop the nitrogen, the vent or the drain. The section, the readings and the trend respond together.",
      "This animation is built in SVG and JavaScript. Pressures, flows, alarms and times are simplified examples, not design data."
    ],
    "keyPoints": [
      "The pressure between the seals stays far below the pump pressure: nitrogen is a buffer gas and does not stop the leakage.",
      "Plan 76: rising pressure shows vapour from the inner seal, or a closed vent.",
      "Plan 75: rising level shows liquid from the inner seal. The collector must stand below the seal.",
      "Plan 72: high nitrogen flow points to the containment seal or the regulator.",
      "Liquid leakage needs a drain. Plans 72 and 76 alone cannot remove it."
    ],
    "chapters": [
      "Overview",
      "Three Plans, Three Jobs",
      "Plan 76: Vapour",
      "Plan 75: Liquid",
      "Plan 72: Nitrogen",
      "Which Plan?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Switch the plans on and off in the panel, and use sliders and buttons to create faults. In \"Find the Fault\" compare pressure, nitrogen flow and level and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 72",
      "Plan 75",
      "Plan 76",
      "containment seal",
      "buffer gas",
      "nitrogen",
      "collector",
      "vent",
      "flare",
      "orifice",
      "arrangement 2",
      "dual unpressurized",
      "dry running",
      "leakage",
      "troubleshooting",
      "exercise",
      "Plan 74"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "plan-74",
    "title": "Plan 74",
    "subtitle": "Pressurized barrier gas for a dual gas seal",
    "category": "api682",
    "summary": "Two dry-running gas seals, face to face, with nitrogen between them at a higher pressure than the pump. See why only nitrogen leaks, what the panel tells you, and how the barrier is lost.",
    "description": [
      "Plan 74 supplies clean nitrogen between the two seals of a pressurized dual gas seal (arrangement 3). The nitrogen pressure is above the product pressure, so nitrogen flows through both seals and no product reaches the air.",
      "Damage either seal, change the regulator setting or the product pressure, stop the nitrogen, block the filter or let dirty gas in. The pressure columns, the enlarged section, the panel and the trend respond together. A table compares Plan 74 with Plans 72 and 53A.",
      "This animation is built in SVG and JavaScript. Pressures, flows, alarms and times are simplified examples, not design data."
    ],
    "keyPoints": [
      "Barrier gas: the nitrogen pressure must always be above the product pressure.",
      "Only nitrogen leaks: a little into the pump and a little to the air.",
      "High flow means that one of the two seals leaks, but not which one.",
      "Low pressure, or a higher product pressure, means that the barrier is in danger.",
      "The faces run dry on a thin gas film, so the nitrogen must be clean."
    ],
    "chapters": [
      "Overview",
      "Barrier Gas",
      "The Seal",
      "The Panel",
      "Seal Leakage",
      "Barrier Lost",
      "74, 72 or 53A?",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Use the sliders and buttons in the panel to change pressures and create faults. In \"Find the Fault\" compare the two pressures and the nitrogen flow and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "Plan 74",
      "barrier gas",
      "nitrogen",
      "dual pressurized",
      "gas seal",
      "face to face",
      "arrangement 3",
      "non-contacting",
      "dry running",
      "regulator",
      "coalescing filter",
      "leakage",
      "troubleshooting",
      "exercise",
      "Plan 72",
      "Plan 53A"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "seal-build",
    "title": "How a Mechanical Seal Is Built",
    "subtitle": "Every part solves one problem. Take a part away and see what happens",
    "category": "pump",
    "summary": "Build a mechanical seal part by part: primary ring, mating ring, O-rings, springs and drive. Take any part out and see where it leaks and what turns.",
    "description": [
      "A shaft goes through the wall of a pump, and the liquid wants to get out. This page starts with that gap and adds one part after the other until a working mechanical seal is complete.",
      "Click on a part to take it out. The section, the front view, the three leakage ways and the trend show what is missing. Change pressure, speed and wear, or put the seal on the atmospheric side.",
      "This animation is built in SVG and JavaScript. Leakage, forces and wear are simplified examples, not design data."
    ],
    "keyPoints": [
      "Two flat rings seal: one turns with the shaft, the other stands still.",
      "O-rings close the ways under the primary ring and around the mating ring.",
      "Springs keep the faces closed when there is no pressure.",
      "The drive makes the primary ring turn, the pin holds the mating ring.",
      "With the seal in the liquid, the pressure helps to close the faces.",
      "The springs push the ring forward when the faces wear.",
      "Five basic parts: primary ring, mating ring, secondary seals, springs and drive."
    ],
    "chapters": [
      "Overview",
      "The First Idea",
      "Keep It Closed",
      "The Second Ring",
      "Make It Turn",
      "Ready for the Pump",
      "Five Basic Parts",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Click on a part in the list to take it out or put it back. In \"Find the Fault\" read the values and choose the part that is missing or worn.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "mechanical seal",
      "pump seal",
      "primary ring",
      "mating ring",
      "O-ring",
      "secondary seal",
      "springs",
      "drive",
      "anti-rotation pin",
      "gland",
      "sleeve",
      "basics",
      "wear",
      "leakage"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "seal-types",
    "title": "Seal Types and Arrangements",
    "subtitle": "One or two seals, springs or bellows, and which way they look",
    "category": "pump",
    "summary": "Choose cartridge or single parts, type A, B or C, arrangement 1, 2 or 3 and the orientation. The section, the pressures and the leakage change with your choice.",
    "description": [
      "Mechanical seals look very different, but four questions are enough to sort them: cartridge or single parts, which type, one seal or two, and which way two seals look.",
      "Choose the seal and see it in section. Change the pressure in the seal chamber and between the seals, let a seal fail, and see which way it leaks. Then choose the right seal for seven services.",
      "This animation is built in SVG and JavaScript. Limits and leakage are simplified examples, not design data."
    ],
    "keyPoints": [
      "A cartridge seal is put together and tested before it goes to the pump.",
      "Type A has springs and a sliding O-ring, type B a metal bellows, type C a bellows with graphite gaskets for hot products.",
      "Arrangement 1 is one seal.",
      "Arrangement 2 has little or no pressure between the seals and is always face to back: with a liquid buffer, or with a containment seal with or without nitrogen.",
      "A containment seal runs dry. The inner seal in front of it can be a wet seal (2CW-CS) or a gas seal (2NC-CS).",
      "Arrangement 3 has a barrier with more pressure than the product: barrier leaks into the product.",
      "Only arrangement 3 has three orientations: face to back, back to back or face to face.",
      "When the barrier pressure is lost, product leaks into the barrier."
    ],
    "chapters": [
      "Overview",
      "Parts or Cartridge",
      "Three Types",
      "Three Arrangements",
      "Inside Arrangement 2",
      "Inside Arrangement 3",
      "When a Seal Fails",
      "Read the Name",
      "Choose the Seal",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. Choose the seal in the list beside the drawing. In \"Choose the Seal\" read the service and pick the best seal.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "mechanical seal",
      "pump seal",
      "API 682",
      "type A",
      "type B",
      "type C",
      "pusher",
      "bellows",
      "cartridge",
      "component seal",
      "arrangement 1",
      "arrangement 2",
      "arrangement 3",
      "face to back",
      "back to back",
      "face to face",
      "buffer",
      "barrier",
      "dual seal",
      "containment seal",
      "2CW-CW",
      "2CW-CS",
      "2NC-CS"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "seal-balance",
    "title": "Balance and Film",
    "subtitle": "What closes the seal faces, and what keeps them apart",
    "category": "pump",
    "summary": "Move the balance diameter of a mechanical seal and watch closing force, film pressure, face temperature and leakage. Shows why too much load makes heat and too little makes leakage.",
    "description": [
      "Product pressure and springs close the faces of a mechanical seal. The thin liquid film between them pushes back. The balance of the seal sets how much load is left for the faces.",
      "Change the balance diameter, pressure, spring force, speed, temperature and liquid. The section, the forces, the two areas and the trends respond together. Compare an unbalanced and a balanced seal, and see what happens when the film boils. Then put the higher pressure on the inside, as in a pressurized dual seal, and see why such a seal needs two steps in the sleeve and an ID balance diameter.",
      "This animation is built in SVG and JavaScript. The values for load, heat and leakage are simplified examples, not design data."
    ],
    "keyPoints": [
      "The film is about 0.5 µm thick, a hair about 76 µm.",
      "The balance is the closing area divided by the face area.",
      "An unbalanced seal has a balance of 1 or more: much load at high pressure.",
      "Too much load makes heat and wear. Too little lets the faces open.",
      "Pressure acts on all wetted surfaces, but only the area between face OD and balance diameter closes the faces.",
      "A balanced seal is typically 0.65 to 0.85: a step in the sleeve makes the face area larger than the closing area.",
      "For pressure from inside the ID balance diameter counts: balance = (ID BD² − ID²) / (OD² − ID²).",
      "With two steps in the sleeve the faces stay closed with pressure from outside and from inside.",
      "A film that boils pushes the faces open again and again."
    ],
    "chapters": [
      "Overview",
      "The Film",
      "What Closes the Faces?",
      "The Balance",
      "Too High, Too Low",
      "Pressure from Inside",
      "Heat and Boiling",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through, the menu on the right to switch chapters and the (i) icons for component details. The sliders work in every chapter. In \"Find the Fault\" read the values under the drawing and the trend, and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "mechanical seal",
      "pump seal",
      "balance",
      "balance ratio",
      "balance diameter",
      "ID balance",
      "pressure from inside",
      "double balanced",
      "barrier",
      "dual seal",
      "balanced",
      "unbalanced",
      "film",
      "lubrication",
      "closing force",
      "opening force",
      "springs",
      "face load",
      "heat",
      "boiling",
      "vapour",
      "leakage",
      "troubleshooting",
      "exercise"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "dgs-seal-gas-control",
    "title": "Seal Gas Control",
    "subtitle": "Flow control vs differential pressure control",
    "category": "dgs",
    "summary": "Two ways to control the primary seal gas supply. Change pipe losses, labyrinth wear and supply pressure, and compare how each method protects both seals.",
    "description": [
      "A dry gas seal needs a steady stream of clean seal gas through the process labyrinth, so that unfiltered process gas stays away from the seal. A control valve sets that stream, steered either by a pressure difference or by the measured flow.",
      "The comparison panel shows both methods under the same conditions. Follow the chapters or move the sliders yourself.",
      "This animation is built in SVG and JavaScript. It uses a simplified pressure loss model with illustrative values, not design data."
    ],
    "keyPoints": [
      "The usual design minimum is about 5 m/s through the process labyrinth.",
      "Pressure control holds a pressure difference. Most of it is lost in the piping, so the flow is only a result.",
      "Flow control acts on the lower of the two seal flows, so both seals get their minimum.",
      "A worn labyrinth lowers the velocity with either method.",
      "Without enough supply pressure neither method works: another source or a booster is needed."
    ],
    "chapters": [
      "Overview",
      "The Goal",
      "Pressure Control",
      "Flow Control",
      "Compare",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Switch the control method at the top, and use the sliders to change the conditions.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "seal gas",
      "flow control",
      "differential pressure",
      "control valve",
      "labyrinth",
      "low select",
      "API 692",
      "control panel"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "dgs-gaspac-l",
    "title": "Gaspac L: Operation and Failures",
    "subtitle": "What the vents tell you",
    "category": "dgs",
    "summary": "See the five gas streams of a tandem seal with intermediate labyrinth, then damage the primary or secondary seal and watch how the vent readings and alarms respond.",
    "description": [
      "The Gaspac L has a primary seal that does the work, a secondary seal as back-up and a nitrogen supply in between. The vent flows and pressures show how healthy both seals are.",
      "Damage a seal, block the vent line or change the nitrogen supply. The section view, trends and alarms respond together, so you can learn to tell a failing seal from another cause.",
      "This animation is built in SVG and JavaScript. It uses a simplified flow model with example values and alarm limits, not design data."
    ],
    "keyPoints": [
      "In normal operation P1 > P2 < P3 > P4 < P5.",
      "Primary seal failure: primary vent flow and pressure both rise.",
      "High vent pressure without more flow points to a blocked vent line or orifice.",
      "Secondary seal failure: primary vent flow drops, because nitrogen escapes through the secondary seal.",
      "A pressure sensor behind the secondary seal (PX) shows secondary leakage earlier."
    ],
    "chapters": [
      "Overview",
      "Normal Operation",
      "Primary Failure",
      "Is It the Seal?",
      "Secondary Failure",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Pick a case at the top, or use the sliders to damage a seal or change the supplies.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Gaspac L",
      "tandem seal",
      "intermediate labyrinth",
      "primary vent",
      "secondary vent",
      "seal failure",
      "troubleshooting",
      "leakage monitoring",
      "alarm",
      "trip",
      "nitrogen"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "dgs-gaspac-d",
    "title": "Gaspac D",
    "subtitle": "Double seal: barrier gas, control and seal failures",
    "category": "dgs",
    "summary": "Follow the barrier gas through a double dry gas seal, compare the two ways to control it, and see what happens when the process side or the atmosphere side fails.",
    "description": [
      "A double seal has two seals back to back with barrier gas between them. The barrier gas pressure is higher than the process pressure, so only clean barrier gas leaks out.",
      "Step through the gas flows and the pressure control, then damage either seal. Both failures start with the same high barrier gas flow. The vent flow shows which side it is, and the differential pressure decides about the trip.",
      "This animation is built in SVG and JavaScript. It uses a simplified flow model with example values and alarm limits, not design data."
    ],
    "keyPoints": [
      "Barrier gas has the highest pressure at the seal: P2 > P1.",
      "The barrier gas flow is the leakage of both seals, so flow control cannot be used.",
      "Fixed pressure for low process pressure, differential pressure control for higher pressure.",
      "High barrier gas flow: one of the seals leaks. The vent flow shows the side.",
      "Differential pressure low-low: trip.",
      "Differential and flow both low: check the supply, not the seal."
    ],
    "chapters": [
      "Overview",
      "Normal Operation",
      "Pressure Control",
      "Process Side Fails",
      "Atmosphere Side Fails",
      "Is It the Seal?",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. The buttons at the top and the sliders work in every chapter. Click the (i) buttons for details of a part.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Gaspac D",
      "double seal",
      "barrier gas",
      "buffer gas",
      "differential pressure",
      "pressure control",
      "toxic gas",
      "seal failure",
      "trip",
      "vent flow",
      "separation gas"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "dgs-standstill",
    "title": "Pressurised Standstill",
    "subtitle": "Stop, settle out and keep the seals clean",
    "category": "dgs",
    "summary": "Stop a compressor step by step: the valves close, the anti-surge valve opens and the pressure settles out. See why the seals lose their clean gas and how to keep it flowing.",
    "description": [
      "When a compressor stops, the inlet and outlet valves lock the gas in and the anti-surge valve lets the pressures equalise. The seals then stand still under settle-out pressure, and the compressor no longer drives its own seal gas.",
      "Follow the stop second by second, compare it with a recorded stop, and try a booster or another gas source. For the seal that closes around the shaft at standstill, see Standstill Seal.",
      "This animation is built in SVG and JavaScript. It uses a simplified model with example values, not design data."
    ],
    "keyPoints": [
      "At a stop: inlet and outlet valves close, the anti-surge valve opens.",
      "Settle-out pressure is higher than suction pressure and depends on the gas volumes on both sides.",
      "Without a pressure difference there is no seal gas flow, and process gas can reach the seals.",
      "A back-up supply must be higher than settle-out pressure, not only suction pressure.",
      "If the anti-surge valve stays closed, the gas flows back through the compressor: surge."
    ],
    "chapters": [
      "Overview",
      "Running",
      "Stop Sequence",
      "Settle-Out Pressure",
      "Seal Gas Is Lost",
      "Keep It Flowing",
      "Restart",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Each step plays a part of the stop and then holds. The Running, Stop and Restart buttons, the sliders and the switches work in every chapter. Click the (i) buttons for details of a part.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "compressor",
      "standstill",
      "settle-out",
      "SOP",
      "anti-surge valve",
      "surge",
      "shutdown",
      "trip",
      "seal gas",
      "booster",
      "balance line",
      "restart"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-separation-seals",
    "title": "Separation Seals",
    "subtitle": "Labyrinth, contacting ring and CIRCPAC",
    "category": "dgs",
    "summary": "The seal between the dry gas seal and the bearing. Compare a labyrinth, a contacting carbon ring, CIRCPAC and CIRCPAC LO on gap, gas use and wear.",
    "description": [
      "A separation seal keeps bearing oil out of the dry gas seal and leakage gas out of the bearing housing. Separation gas enters in the middle and must flow to both sides at 5 m/s or more.",
      "Switch between four designs and see how the gap changes when the shaft warms up, cools down or runs off centre, and what that does to the gas consumption.",
      "This animation is built in SVG and JavaScript. Consumption is shown in relative numbers; gaps, velocities and wear are simplified examples, not design data."
    ],
    "keyPoints": [
      "Two streams of separation gas, at least 5 m/s each: one to the vent, one to the bearing.",
      "Separation gas on before the lube oil pump starts.",
      "Labyrinth: wide fixed gap, no wear, highest gas consumption.",
      "Contacting ring: little gas when new, then wear, carbon dust and a changing gap.",
      "CIRCPAC: fixed bore without contact, uses more gas when the shaft is cold.",
      "CIRCPAC LO: floats on a thin gas film, almost the same consumption running and at standstill."
    ],
    "chapters": [
      "Overview",
      "Two Streams",
      "Labyrinth",
      "Contacting Ring",
      "CIRCPAC",
      "CIRCPAC LO",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. The four designs at the top, the sliders and the switches work in every chapter. Click the (i) buttons for details of a part.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "separation seal",
      "separation gas",
      "labyrinth",
      "carbon ring",
      "CIRCPAC",
      "CIRCPAC LO",
      "lift-off",
      "bearing",
      "oil mist",
      "nitrogen",
      "gas consumption",
      "wear"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-contamination",
    "title": "Contamination and Hang-Up",
    "subtitle": "What dirt does to a dry gas seal, and how to find its source",
    "category": "dgs",
    "summary": "See how liquid, solids and a stuck ring change the gap and the leakage, then use the traces in the seal to find where the dirt came in.",
    "description": [
      "Contamination is the number one cause of dry gas seal failures. A moving close-up of the seal faces shows what liquid, solids in the grooves and deposits at the dynamic sealing element do to the gap, the leakage and the face temperature.",
      "The second part works like an inspection. Eight sources of contamination each leave their own traces in a tandem seal. An exercise with random cases lets you find the source yourself. For the basics of the gas film, see the Dry Gas Seal animation.",
      "This animation is built in SVG and JavaScript. Gap, movement, leakage, temperature and wear come from a simplified model with example values, not design data."
    ],
    "keyPoints": [
      "Leakage that jumps up and down is a typical sign of liquid.",
      "Filled grooves lower the gap and the leakage first. Then the faces touch and wear.",
      "Hang-up: a stuck ring cannot follow the shaft, so the gap opens or the faces touch.",
      "Liquid, solids and contact heat the faces. Heat means wear, and in the end broken faces.",
      "Dirt on the high pressure side came with the gas. Dirt on the low pressure side came from the vent, or formed in the seal.",
      "Never start a seal with faces stuck together by liquid.",
      "Look before you clean: seal cavity, seal gas filter and the pipes behind it."
    ],
    "chapters": [
      "Overview",
      "Liquid",
      "Solids",
      "Hang-Up",
      "Where From?",
      "Broken Faces",
      "Find the Source",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Move the sliders to contaminate the seal and press \"fit a clean seal\" to start again. Click a source in the list to see its traces. In \"Find the Source\" the list holds the answers.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "contamination",
      "hang-up",
      "liquid",
      "particles",
      "sulfur",
      "oil",
      "grease",
      "filter",
      "leakage",
      "inspection",
      "failure analysis",
      "dynamic sealing element",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-cleanpac",
    "title": "Cleanpac",
    "subtitle": "How seal gas filters remove liquid and dirt",
    "category": "dgs",
    "summary": "Look inside the Cleanpac D, F, F Cyclone and DL duplex filter. See how mesh, vanes, cyclone and coalescing filter catch drops of different size.",
    "description": [
      "Cleanpac filters protect the dry gas seal from liquid and dirt in the seal gas. This page compares four types in one place: the D demister with coarse and fine mesh, the F with vane pack and coalescing filter, the F Cyclone, and the DL duplex filter.",
      "A close-up shows how each stage works. Big drops are too heavy to follow the gas and hit the surface, fine mist needs a coalescing filter. A chart shows what is left after each stage for four droplet sizes. On the duplex filter you can change over to the standby filter while the gas flows.",
      "This animation is built in SVG and JavaScript. Apart from the data sheets, all values are simplified examples, not design data."
    ],
    "keyPoints": [
      "Remove bulk liquid first, then fine mist.",
      "Cleanpac D: plate, coarse and fine mesh. A pre-filter for drops of 15 µm and larger.",
      "Cleanpac F: vane pack, then coalescing filter from the inside to the outside, 99.9 % at 0.3 µm.",
      "F Cyclone: a conical cyclone spins heavy drops and solids to the wall before the coalescing filter, 99.95 % at 0.3 µm.",
      "DL: two filters, fill the standby filter first, then change over without a stop.",
      "Watch the liquid level and the pressure drop across the element."
    ],
    "chapters": [
      "Overview",
      "Cleanpac D",
      "Cleanpac F",
      "F Cyclone",
      "Duplex Filter",
      "Problems",
      "Which One?",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Choose a type with the buttons at the top and a stage with the tabs above the close-up. Change liquid, dust and gas flow with the sliders. In \"Which One?\" the type buttons are the answers.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "seal gas",
      "filter",
      "Cleanpac",
      "demister",
      "mesh pad",
      "vane pack",
      "cyclone",
      "coalescing filter",
      "duplex filter",
      "changeover",
      "liquid",
      "knock-out",
      "differential pressure",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-drypac",
    "title": "Drypac",
    "subtitle": "Keeping seal gas dry by heating it",
    "category": "dgs",
    "summary": "Look inside a Drypac seal gas heater, see how the outlet temperature is controlled, and follow the gas through a conditioning skid with Cleanpac filter, Ampliflow booster and heater to the seal. A chapter on sulfur shows how heat keeps powder off the seal faces.",
    "description": [
      "A filter removes the liquid that is already in the seal gas. But the gas that leaves the filter is still at its dew point, and new liquid forms as soon as the pressure or the temperature falls. A Drypac heats the gas to at least 20 °C above its dew point.",
      "The heater is shown in section: electric heating rods with the gas tube wound around them, and the temperature control. A third view shows the seal faces: sulfur that is dissolved in the gas becomes solid on the dam, near the inner edge, when the gas gets too cold. The second view shows the complete skid up to the primary seal of a tandem GASPAC, with the gas temperature and the dew point on the whole way. Change flow, temperature and liquid, switch parts on and off, and find four typical faults.",
      "This animation is built in SVG and JavaScript. Power, flows, times and faults are simplified examples, not design data."
    ],
    "keyPoints": [
      "A filter takes out liquid, a heater keeps new liquid from forming.",
      "The gas stays inside its own tube and never touches the heating rods.",
      "The temperature is measured and controlled at the heater outlet.",
      "Keep at least 20 °C (36 °F) superheat, all the way to the vent.",
      "Sulfur can form a layer near the inner edge of the faces. It opens the gap and the leakage rises.",
      "Heating the gas up to 120 °C has proved to be enough against sulfur.",
      "The heater must be on before the compressor starts.",
      "At standstill the gas must keep moving, or it cools down in the pipe."
    ],
    "chapters": [
      "Overview",
      "The Heater",
      "Control",
      "Filter and Heat",
      "Sulfur",
      "Stop and Start",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Switch between the heater, the complete skid and the seal faces at the top. Change the gas, the flow and the heater setting with the sliders, and switch heater, filter, compressor and booster on and off. In \"Find the Fault\" compare the readings and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Drypac",
      "heater",
      "superheat",
      "dew point",
      "sulfur",
      "elemental sulfur",
      "H2S",
      "iron sulfide",
      "deposit",
      "condensation",
      "seal gas",
      "conditioning skid",
      "Cleanpac",
      "Ampliflow",
      "temperature control",
      "troubleshooting",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-genpac",
    "title": "Genpac",
    "subtitle": "Making nitrogen from compressed air",
    "category": "dgs",
    "summary": "Follow compressed air through the filters and membranes of a Genpac nitrogen generator to the separation seal, look inside a membrane, and see why purity and flow belong together.",
    "description": [
      "Separation seals need an inert gas, normally nitrogen. Where no nitrogen is available, a Genpac makes it on site from compressed air.",
      "The panel is shown with its air filters, carbon filters and three membranes in series, up to the separation seal of a GASPAC. A second view opens a membrane: oxygen and water vapour leave through the walls of thin hollow fibres, nitrogen stays inside. Change flow, air pressure, temperature and dew point, let oil pass the carbon filter, and find five typical faults.",
      "This animation is built in SVG and JavaScript. Membrane values, times and faults are simplified examples, not design data."
    ],
    "keyPoints": [
      "The Genpac takes the oxygen out of the air. What is left is nitrogen.",
      "Oxygen and water vapour pass the fibre wall much faster than nitrogen.",
      "More flow means less purity. The standard sizes give 95 %, 99 % is possible.",
      "Water makes the membrane less effective for a time, oil destroys it.",
      "The air must be instrument air: dry, free of oil, 2.2 to 40 °C.",
      "Two filters per stage: change one while the other one works."
    ],
    "chapters": [
      "Overview",
      "The Panel",
      "The Membrane",
      "Purity and Flow",
      "Air Quality",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Switch between the complete panel and the inside of a membrane at the top. Change the flow and the air with the sliders, and choose panel size, oil, carbon filter and air filter with the buttons. In \"Find the Fault\" compare the readings and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Genpac",
      "nitrogen",
      "nitrogen generator",
      "membrane",
      "separation seal",
      "separation gas",
      "instrument air",
      "purity",
      "oxygen",
      "carbon filter",
      "troubleshooting",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-misalignment",
    "title": "Misalignment and Swash",
    "subtitle": "How a small tilt wears out the dynamic sealing element",
    "category": "dgs",
    "summary": "See how a seal that is not square to the shaft moves forwards and backwards once per turn, and how this wears out the O-ring or PTFE lip behind the stationary ring.",
    "description": [
      "A dry gas seal must sit exactly square to the shaft. If the landing surface or the nut is not true, or the nut tilts in the clearance of its thread, the rotating part is tilted. With every turn it moves forwards and backwards. This is called swash.",
      "The section shows a tandem GASPAC seal with the tilt much enlarged. A second section shows the thread and the nut, and how the clearance between them lets the nut tilt. The close-up shows the dynamic sealing element: a small movement only makes it flex, a larger one makes it rub on the retainer with every turn. Charts show the movement, the wear and the leakage.",
      "This animation is built in SVG and JavaScript. The limits, wear and leakage values are simplified examples, not design data."
    ],
    "keyPoints": [
      "A tilted seal moves forwards and backwards once per turn: swash.",
      "Causes: landing surface not flat or not square, nut tilted in its thread clearance, thread not in line, deformed shaft nut.",
      "The gas pressure presses the parts together with a great force and makes the error show.",
      "Small movement: the dynamic sealing element flexes. Large movement: it rubs and wears.",
      "The O-ring is worn flat, the PTFE lip becomes thin and torn. The leakage goes up.",
      "Find the cause of the tilt before you fit a new element or seal."
    ],
    "chapters": [
      "Overview",
      "Causes",
      "Swash",
      "The Element",
      "Wear",
      "Find the Cause",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Choose a cause with the buttons at the top. Change the assembly error (for the nut thread: the clearance), gas pressure and speed with the sliders, and switch between O-ring and PTFE lip seal. In \"Find the Cause\" the buttons at the top are the answers.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "misalignment",
      "swash",
      "dynamic sealing element",
      "O-ring",
      "PTFE",
      "lip seal",
      "shaft nut",
      "landing surface",
      "wear",
      "leakage",
      "installation",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-low-pressure",
    "title": "Low Pressure Applications",
    "subtitle": "Keeping the pressures in the right order",
    "category": "dgs",
    "summary": "See why a dry gas seal gets into trouble when the suction pressure is close to atmospheric or the flare pressure rises, and how a process side carbon ring or a double seal keeps the gas flowing the right way.",
    "description": [
      "A dry gas seal needs a higher pressure in front of its faces than behind them, at least 0.2 to 0.5 bar. With a suction pressure close to atmospheric, the pressure in the primary vent can become higher than the seal gas pressure. Then the gas flows backwards through the primary seal.",
      "The section shows a tandem GASPAC seal with the vent line to the flare header, or a GASPAC D double seal. Change the suction pressure, the flare pressure and the seal gas flow and watch the transmitters, the pressure order and the direction of the gas in the seal. A table compares labyrinth, carbon ring and double seal at the same conditions.",
      "This animation is built in SVG and JavaScript. The pressures and flows are simplified examples, not design data."
    ],
    "keyPoints": [
      "Tandem seal: P1 > P2 < P3 > P4, with at least 0.2 to 0.5 bar across each seal.",
      "Low suction pressure or high flare pressure can turn the order around.",
      "A check valve stops flare gas, but it does not lower the pressure in the primary vent.",
      "With a labyrinth, more seal gas hardly raises the pressure. With a process side carbon ring it does.",
      "Double seal: the barrier gas has its own supply and always the highest pressure."
    ],
    "chapters": [
      "Overview",
      "The Right Order",
      "What Goes Wrong",
      "Carbon Ring",
      "Double Seal",
      "Try It",
      "Right Choice",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Choose labyrinth, carbon ring or double seal at the top. Change the pressures and the gas flow with the sliders, and switch the nitrogen on and off. In \"Right Choice\" read the case and choose the best measure.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "low pressure",
      "suction pressure",
      "flare",
      "primary vent",
      "check valve",
      "reverse pressure",
      "differential pressure",
      "carbon ring",
      "CIRCPAC",
      "double seal",
      "Gaspac D",
      "barrier gas",
      "exercise"
    ],
    "added": "2026-12-31"
  },
  {
    "id": "dgs-panel-troubleshooting",
    "title": "Gas Panel Troubleshooting",
    "subtitle": "Read the vents and alarms, find the cause",
    "category": "dgs",
    "summary": "Read the supplies, vents and alarms of a Gaspac L, check the parts and find the cause. With worked examples and a simulator that hides a new fault every time.",
    "description": [
      "Three supplies feed a Gaspac L and two vents carry the leakage away. Trouble often shows first as a high or low flow or pressure in a vent, and several causes can give the same alarm.",
      "Worked examples show how to tell them apart, and a switch shows how pressure control and flow control change the symptoms. The simulator then hides one of 36 faults in the supplies, the vents or the seal: check the parts, choose an action and see whether the alarms clear.",
      "This animation is built in SVG and JavaScript. It uses a simplified flow model with example values and alarm limits, not design data."
    ],
    "keyPoints": [
      "Vent flow and pressure both high: a leaking seal.",
      "Vent pressure high with low flow: a blocked vent line.",
      "Primary vent low with secondary vent high: the secondary seal.",
      "Primary vent low with low nitrogen flow: the supply, not the seal.",
      "With flow control, a failed primary seal shows in the vent but not in the seal gas flow.",
      "Both nitrogen lines low together: check the plant nitrogen first.",
      "One reading that fits nothing: check the instrument."
    ],
    "chapters": [
      "Overview",
      "Read the Panel",
      "Supply Faults",
      "Vent Alarms",
      "Control Method",
      "Simulator",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Click any part to check it and to choose an action. In the Simulator chapter, press New case for any hidden fault or Vent case for one that shows up in the vents.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Gaspac L",
      "troubleshooting",
      "simulator",
      "seal gas panel",
      "primary vent",
      "secondary vent",
      "seal failure",
      "filter",
      "regulator",
      "transmitter",
      "alarm",
      "nitrogen",
      "separation gas",
      "flow control",
      "pressure control"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "dgs-trends",
    "title": "Reading the Trends",
    "subtitle": "Find the fault in 24 hours of readings",
    "category": "dgs",
    "summary": "Follow the pressure, flow and differential pressure trends of a Gaspac L gas panel over 24 hours. Switch readings on and off, mark what changes and find out what is wrong.",
    "description": [
      "An alarm only tells you that a limit is passed. A trend shows when a change began, how fast it went and which readings moved with it.",
      "Fifteen readings can be switched on and off, each on its own scale or all together in percent of normal. Worked examples show slow and sudden changes, readings that belong together and odd shapes. Then the page hides a fault: mark the readings that change and choose the cause, if you can before the first alarm.",
      "This animation is built in SVG and JavaScript. The trends are simulated with a simplified flow model, example values and example alarm limits, not design data."
    ],
    "keyPoints": [
      "Slow change: something builds up. Sudden change: something happened.",
      "Vent flow and pressure both up: a leaking seal. Pressure up and flow down: a blockage.",
      "One reading that moves alone: doubt the instrument.",
      "Two lines at the same minute: look for what they share.",
      "A swinging or a completely flat reading gives no alarm, but it is not normal.",
      "Compare with the compressor pressure before you blame the panel."
    ],
    "chapters": [
      "Overview",
      "How to Read",
      "Compare Readings",
      "Odd Shapes",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Switch readings on and off in the list or in the small drawing, and move over the chart to read values. In Find the Fault, mark the readings that change and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Gaspac L",
      "trends",
      "troubleshooting",
      "simulator",
      "seal gas panel",
      "pressure",
      "flow",
      "differential pressure",
      "alarm",
      "transmitter",
      "primary vent",
      "secondary vent"
    ],
    "added": "2027-01-01"
  },
  {
    "id": "dgs-film-stiffness",
    "title": "Film Stiffness and Gap",
    "subtitle": "Why the seal faces stay about 3 µm apart",
    "category": "dgs",
    "summary": "Push the rotating ring and watch the gas film bring the gap back to about 3 µm. With live force curves, film stiffness, vibration and friction.",
    "description": [
      "The faces of a dry gas seal run about 3 µm apart, and nothing adjusts that gap from outside. The gas film does it by itself: a smaller gap gives more opening force, a larger gap gives less.",
      "Step through the force balance and the five positions of the self-correcting gap, then try it yourself: move the rotating ring, change pressure and speed, add shaft vibration or friction of the dynamic sealing element, and compare the T-groove with the APGS groove.",
      "This animation is built in SVG and JavaScript. It uses a simplified gas film model, not design data."
    ],
    "keyPoints": [
      "The gap is where opening and closing force are equal.",
      "Smaller gap: more opening force. Larger gap: less.",
      "Film stiffness is the change in force for each µm of gap.",
      "The film is stiffer when the gap is smaller.",
      "The stationary ring must be free to move: friction makes the gap swing.",
      "Only clean, dry gas fits into 3 µm."
    ],
    "chapters": [
      "Overview",
      "Two Principles",
      "Force Balance",
      "Self-correcting",
      "Stiffness",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. The sliders and buttons work in every chapter. Use Lower chart to switch between movement and stiffness.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "gas film",
      "film stiffness",
      "seal gap",
      "opening force",
      "closing force",
      "hydrostatic",
      "hydrodynamic",
      "T-groove",
      "APGS",
      "vibration",
      "dynamic sealing element"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "dgs-joule-thomson",
    "title": "Joule-Thomson Effect",
    "subtitle": "Why seal gas needs superheat",
    "category": "dgs",
    "summary": "Follow seal gas through the heater, control valve and seal faces while it cools at every pressure drop. See why it cools, when it crosses the dew line and how hot the heater must be.",
    "description": [
      "Most gases cool down when they expand. Seal gas that looks dry at the supply can therefore form liquid in the control valve or between the seal faces, where it can damage the seal.",
      "The seal gas line and the pressure-temperature chart run together, so you can see each pressure drop in both. Change the heater, the pressures, the gas composition and the cooling in the vent line.",
      "This animation is built in SVG and JavaScript. It uses one example dew line and a fixed Joule-Thomson coefficient, so it is not suitable for heater sizing."
    ],
    "keyPoints": [
      "Most gases cool when their pressure drops without heat or work: the Joule-Thomson effect.",
      "Hydrogen warms up slightly instead.",
      "Liquid forms when the gas crosses its dew line, even if the supply was dry.",
      "A heavier gas or a cold vent line can use up the margin while the heater setting stays the same.",
      "Keep seal gas at least 20 °C (36 °F) above its dew point along the whole path to the vent.",
      "Higher supply pressure means more cooling, so the gas has to start hotter."
    ],
    "chapters": [
      "Overview",
      "Why It Cools",
      "The Dew Line",
      "At the Seal",
      "The Heater",
      "What Can Change",
      "Try It",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Use the sliders to change the heater and the gas conditions, compare gases at the top, and choose a gas above the graph to see its slope. In Try It, find the right heater setting for four cases.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Joule-Thomson",
      "dew point",
      "dew line",
      "superheat",
      "heater",
      "Drypac",
      "condensation",
      "seal gas",
      "isenthalpic"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "ampliflow-piston-booster",
    "title": "Ampliflow™ Piston Booster",
    "subtitle": "Air-driven seal gas booster",
    "category": "dgs",
    "summary": "See inside the air-driven piston booster that keeps seal gas flowing when the compressor has no pressure difference. Follow the strokes, valve and check valves, then change the operating conditions.",
    "description": [
      "When the compressor starts, recycles or stands still under pressure, it cannot push seal gas to its own dry gas seals. The piston booster takes over, using plant air or nitrogen as its drive.",
      "The section view shows the 5/2 solenoid valve, both pistons and the four check valves working together, in slow motion. The sliders show what limits the flow.",
      "This animation is built in SVG and JavaScript. Performance comes from a simplified force balance based on the bore and rod sizes, not from design data."
    ],
    "keyPoints": [
      "The booster starts when seal gas pressure is less than 5 bar above sealing pressure.",
      "It is double acting: every stroke sends gas to the seals.",
      "The air piston has about 1.3 times the area of the gas piston.",
      "Cycle rate sets the flow, drive air pressure sets the available pressure rise.",
      "High sealing pressure pushes on the rod and leaves less force for pumping."
    ],
    "chapters": [
      "Overview",
      "When It Runs",
      "Working Principle",
      "Performance",
      "Monitoring",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Click the (i) buttons for details, and use the sliders to change the conditions.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Ampliflow",
      "piston booster",
      "seal gas booster",
      "reciprocating",
      "5/2 valve",
      "solenoid",
      "check valve",
      "drive air",
      "standstill"
    ],
    "added": "2026-12-30"
  },
  {
    "id": "ampliflow-tboost",
    "title": "Ampliflow™ T-Boost",
    "subtitle": "Seal gas flow when the compressor cannot deliver it",
    "category": "dgs",
    "summary": "See why seal gas stops in recycle and at standstill, and how the T-Boost keeps it moving. Look inside the booster, follow the gas around the impeller and find five faults.",
    "description": [
      "A dry gas seal needs clean seal gas all the time. The compressor can only push this gas through the panel when its discharge pressure is well above the suction pressure. Below 5 bar difference, the T-Boost starts.",
      "Three views belong together: the booster in the seal gas system, the booster in section with its magnetic coupling and ceramic shell, and the impeller with its side channel and performance curve. Change the compressor state and the booster speed, and compare the seal gas flow with and without a T-Boost.",
      "The booster is shown with one impeller. This animation is built in SVG and JavaScript with a simplified model and example values, so it is not suitable for booster selection."
    ],
    "keyPoints": [
      "In recycle and at standstill there is too little pressure difference to drive the seal gas.",
      "The T-Boost starts below 5 bar and keeps the seal gas flowing while the compressor is under pressure.",
      "A magnetic coupling drives the impeller through a ceramic shell, so no shaft seal is needed.",
      "The gas passes the blades many times on its way around the wheel and gains pressure each time."
    ],
    "chapters": [
      "Overview",
      "The Problem",
      "With T-Boost",
      "Inside",
      "The Impeller",
      "Speed and Flow",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Select Play all chapters for a guided tour, or choose a chapter on the right. Select a blue information icon for details. The buttons above the drawing switch between the system, the inside of the booster and the impeller.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "TBoost",
      "Ampliflow",
      "booster",
      "compressor",
      "seal gas",
      "recycle",
      "standstill"
    ]
  },
  {
    "id": "dgs-aux-system",
    "title": "Dry Gas Seal Auxiliary System",
    "subtitle": "Know the connections, build the lines",
    "category": "dgs",
    "summary": "Close the valves of a tandem gas seal and see what happens inside. Then build the gas lines yourself: drag the parts into place, open the gas, connect the full panel and repair lines that were built wrong.",
    "description": [
      "A tandem dry gas seal has three gas supplies and two vents. Close one of the valves and the gas colours and arrows in the seal show which gas goes where it should not.",
      "In the building chapters the line is empty. Drag the parts to their places and open the gas: a mistake shows its result in the seal and is explained. Some parts do not belong in the line. Further levels add pressure and flow control with bypass and reference line, the ports of a tandem seal and of the Gaspac D, and lines with a hidden mistake. Practice mode gives hints, test mode gives one try.",
      "This animation is built in SVG and JavaScript. Lines and readings are simplified examples, not a design."
    ],
    "keyPoints": [
      "Primary seal gas keeps unfiltered process gas away from the seal faces.",
      "A closed primary vent puts the pressure on the secondary seal.",
      "Nitrogen between the seals keeps the primary leakage out of the secondary vent.",
      "Without separation gas, bearing oil can reach the gas seal."
    ],
    "chapters": [
      "Connections",
      "Primary Lines",
      "Secondary Lines",
      "Separation Gas",
      "Pressure or Flow Control",
      "The Full Panel",
      "Gaspac D",
      "Find the Mistake"
    ],
    "howTo": "Click a valve to open or close it, and the (i) buttons for details. In the building chapters, drag a part to a numbered place, or click the part and then the place. Press Open the gas to test the line.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "Gaspac L",
      "compressor",
      "tandem",
      "seal gas",
      "vent",
      "separation gas",
      "nitrogen",
      "puzzle",
      "exercise",
      "Gaspac D",
      "PDIT",
      "bypass",
      "flow control",
      "pressure control",
      "drag and drop",
      "seal gas panel"
    ],
    "added": "2027-01-02"
  },
  {
    "id": "dgs-standstill-seal",
    "title": "Standstill Seal",
    "subtitle": "Activation and deactivation",
    "category": "dgs",
    "summary": "How a standstill seal is activated when the compressor stops and released before it starts again, with the control panel and pressure readings.",
    "description": [
      "A compressor with dry gas seals at both ends, connected to a standstill seal control panel. During normal running the standstill seal is not activated and the dry gas seals work as usual.",
      "The Activation chapter shows how the panel pressurizes the standstill seal so it closes around the shaft once the compressor stops; the Deactivation chapter shows it being released before the compressor is restarted. Gauges on both sides show the pressure at each step."
    ],
    "keyPoints": [
      "During normal operation the standstill seal is open and does not touch the shaft.",
      "Activation is pneumatic, controlled from the panel - watch the pressure gauges and indicator lamp.",
      "Deactivation must be confirmed before the compressor restarts."
    ],
    "chapters": [
      "Activation",
      "Deactivation"
    ],
    "howTo": "Use the Next button to advance and the Activation / Deactivation menu to switch phases. Click the (i) icons for details.",
    "width": 2226,
    "height": 1080,
    "tags": [
      "dry gas seal",
      "DGS",
      "compressor",
      "standstill",
      "control panel",
      "shutdown"
    ]
  },
  {
    "id": "dgs-gas-film",
    "title": "Dry Gas Seal",
    "subtitle": "Lift-off, film thickness and failure modes",
    "category": "dgs",
    "summary": "Half section of a compressor dry gas seal: run the shaft up and watch the T-grooves lift the stationary face on a gas film, then compare normal running with vibration, face damage and hang-up.",
    "description": [
      "A non-contacting mechanical seal for centrifugal compressors. T-grooves in the rotating face pump gas radially inward as the shaft turns; the pressurised film lifts the spring-loaded stationary face off the rotor and holds a running clearance of a few microns.",
      "Run the shaft up or coast it down and follow the film thickness, vent leakage, face temperature and vibration spectrum. Detail views show the face interface (film gap exaggerated) and the T-groove pattern on the rotating face."
    ],
    "keyPoints": [
      "The film only forms with speed: at standstill the faces are in contact.",
      "Excessive vibration: if the rotor shuttles axially faster than the springs can follow, the film modulates and the faces touch on each closing stroke.",
      "Worn T-grooves lose pumping capacity: the film cannot carry the closing force and vent leakage climbs.",
      "A seized dynamic sealing element can hang the stationary face open, sending gas straight to the vent."
    ],
    "chapters": [
      "Normal operation",
      "Excessive vibration",
      "Face damage",
      "Hang-up - faces open"
    ],
    "howTo": "Use Run-up and Coast down or the speed slider, pick a condition on the right, and hover over any numbered part for details. Scroll down for the face detail and T-groove views.",
    "width": 1600,
    "height": 1000,
    "tags": [
      "dry gas seal",
      "DGS",
      "compressor",
      "gas film",
      "T-groove",
      "vibration",
      "hang-up"
    ]
  },
  {
    "id": "wet-seal-basics",
    "title": "Wet Seal",
    "subtitle": "A film of oil keeps the gas inside",
    "category": "wet",
    "summary": "See how an oil lubricated compressor seal works: three ways for the oil, waves that lift the faces, the seal oil system, and what happens when the oil pressure is lost.",
    "description": [
      "Before the dry gas seal, compressors were sealed with oil, and many of these seals are still running. The oil pressure is always a little higher than the gas pressure, so a few drops of oil leak to the gas, but no gas comes out.",
      "The page shows a Turbopac with floating ring, a double seal and an old bushing seal in section, and the complete seal oil system with tank, pumps, cooler, filter, pressure control and sour oil trap. Change speed, pressures, oil flow and oil temperature, and find five typical faults.",
      "This animation is built in SVG and JavaScript. Temperatures at the faces, damage and time are simplified examples, not design data."
    ],
    "keyPoints": [
      "The oil pressure stays 3 to 5 bar above the gas pressure.",
      "Most of the oil only cools. A few litres per day go to the gas and become sour oil.",
      "Small waves in the face lift the rings apart at speed.",
      "Too little oil flow makes hot faces and coke.",
      "At standstill the seal also holds reverse pressure. Running like this destroys the faces.",
      "A Turbopac loses 2 to 10 litres per day, a bushing seal hundreds or more."
    ],
    "chapters": [
      "Overview",
      "Three Ways for the Oil",
      "Between the Faces",
      "The Oil System",
      "Types",
      "Stop and Start",
      "Find the Fault",
      "Summary"
    ],
    "howTo": "Use the Next / Back buttons (or the arrow keys) to step through and the menu on the right to switch chapters. Choose single, double or bushing seal or the oil system at the top, and one of three pictures at the lower left. Change the conditions with the sliders. In \"Find the Fault\" compare the readings and choose the cause.",
    "width": 1980,
    "height": 1080,
    "tags": [
      "wet seal",
      "oil seal",
      "Turbopac",
      "seal oil",
      "sour oil",
      "floating ring",
      "bushing seal",
      "double seal",
      "compressor",
      "coking",
      "reverse pressure",
      "troubleshooting",
      "exercise"
    ],
    "added": "2026-12-31"
  }
]
/*CATALOG-END*/;
