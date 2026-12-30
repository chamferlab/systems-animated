# Dry gas seal animations – plan

Source: "Compressor Seal & Systems Training Final - Update - 05-NOV-2025.pptx" (491 slides, 470 MB, kept out of git).
One animation per topic, same look: yellow = clean seal gas, red = process gas, steps on the right, sliders where it helps.
The existing "Dry Gas Seal Auxiliary System" (Adobe Animate export) stays as the introduction to the gas connections.

| # | Topic | Slides | Status |
|---|---|---|---|
| 1 | Seal gas control: flow vs differential pressure (`dgs-seal-gas-control`) | 197–208 | first version, to review |
| 2a | Ampliflow piston booster (`ampliflow-piston-booster`) | 276–287 | first version, to review |
| 2b | Ampliflow T-Boost (`ampliflow-tboost`) | 292–299 | done with Codex |
| 3 | Joule-Thomson effect | 193, 258–262, 345 | next |
| 4.1 | Gaspac L: normal operation | 241–242, 319, 326 | |
| 4.2 | Gaspac L: primary seal failure, high primary vent pressure | 320–321, 404–407 | |
| 4.3 | Gaspac L: secondary seal failure, high secondary vent pressure | 322–323, 327–328 | |

## Ideas per topic

- **2 Ampliflow:** G-Boost (288–291) is left out for now. T-Boost has small gaps at the pipe joints that could be closed.
- **3 Joule-Thomson:** pressure-temperature chart with dew line; a gas moves through filter, control valve, orifice and seal faces and cools at each drop. Sliders for supply temperature and pressure; the heater keeps the gas 20 °C above dew point (slide 262).
- **4 Gaspac L:** one drawing with the five gas streams (F1–F5, P1–P5) and vent instruments; a switch for normal, primary failure, primary aggravated, secondary failure, secondary aggravated. Then a checklist step from slides 405–407.

## To confirm in the deck

- Slide 201 shows the reference pressure from the balance line; the API 692 extract on slide 199 says it shall not be taken there. The animation follows API 692.
- Slides 322–323: a secondary seal failure shows as LOW primary vent flow. High secondary vent pressure is only seen when that vent is monitored (slides 327–328). Topic 4.3 should show both.
- T-Boost rating: 320 barg on slides 295–296, 230 bar in their speaker notes.
- Piston booster cycle rate: maximum 60 cycles per minute on slide 283, but slide 286 mentions timers for 40 to 90. The animation uses 60.
