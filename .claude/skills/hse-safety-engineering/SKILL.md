---
name: hse-safety-engineering
description: >-
  Safety engineer toolkit for a water park, resort hotel and beach club: risk analysis (HIRA, JSA,
  HAZOP, What-if, FMEA, fault tree, bow-tie, LOPA, SIL / PL, ALARP, management of change), technical
  limits (noise, vibration, manual handling, gases, confined space, hot work, height, lifting,
  excavation, machinery, lockout, electrical safety near pools, suction entrapment, crowd density,
  egress, chemicals), ISO 45001 / 14001 audits, legal register, KPI statistics, cost-benefit, and a
  tested calculator. Use it whenever a safety task needs a method, a calculation, a limit or a
  technical judgement: "is this lift safe", "how many people can this deck hold", "fall clearance",
  "noise in the pump room", "risk assessment for a new ride or event", "LTIFR went up, is it real",
  "how much chlorine", "review this method statement", "what permit is needed", even if the user
  never says "engineering".
---

# HSE safety engineering

This skill adds the engineering side to the `hse-manager` agent: how to analyse a risk, which
number to check it against, and how to calculate it. It does not repeat what the other HSE
skills already hold; the table below says where each subject lives.

## Where each safety engineer skill lives

| Safety engineer skill | Go to |
| --- | --- |
| Hazard identification and risk analysis (HIRA, JSA, HAZOP, FMEA, FTA, ETA, bow-tie, LOPA), ALARP, MOC, PSSR | `references/risk-analysis-methods.md` |
| Safety functions, interlocks, E-stops, SIL / PL | `references/risk-analysis-methods.md` §8 |
| Occupational hygiene (noise, vibration, gases, chemicals), ergonomics | `references/technical-limits.md` §1-3 |
| High-risk work (height, lifting, confined space, hot work, excavation, electrical, lockout) | `references/technical-limits.md` §4-9 |
| Machinery, pool suction and hydraulics, pressure, temporary structures | `references/technical-limits.md` §10-12 |
| Crowd density, capacity, egress | `references/technical-limits.md` §13 |
| Chemical storage, dosing, gas release, environment | `references/technical-limits.md` §14-15 |
| ISO 45001 / 14001 audits, legal register, contractor control, competence | `references/management-and-data.md` |
| KPI statistics, trend tests, cost-benefit | `references/management-and-data.md` |
| Any calculation | `scripts/safety_calc.py` |
| Qatar law, heat stress, water quality, slide standards, benchmarks | `hse-safety-knowledge` skill |
| Fire systems, Civil Defence, impairments, plant rooms | `hse-fire-mechanical-civildefence` skill |
| Ride and slide inspection, TÜV, NDT, maintenance | `amusement-ride-safety-tuv` skill |
| Slide operating limits, FLS drawings | `meryal-whitewater-fls-knowledge`, `qetaifan-fls-drawing-locator` skills |
| Investigation, RCA, CAPA | `hse-incident-investigation` skill |
| Official forms, permits, checklists | `hse-forms-library` skill |
| Tone, emails, coaching, meetings | `hse-hospitality-leadership` skill |

If a listed skill is not installed in the session, say so and continue with what is available.

## How to work a safety engineering question

1. **Imminent danger first.** If people are exposed now (missing pool suction grille, gas smell,
   unprotected edge, bypassed interlock), the first line of the answer is "stop and make safe",
   then the analysis.
2. **State the hazard and the credible worst case** in one line each. Rating the average outcome
   hides the severe one: a slip on a slide tower stair is normally a bruise, credibly a fatal fall.
3. **Choose the lightest method that fits** (table below). A HAZOP for a wet floor wastes
   people's time; a 5×5 matrix alone for a new ride misses the failure that matters.
4. **Find the limit that governs.** Order: Qatar law, then manufacturer's manual, then brand
   standard, then international standard. Where they differ, the stricter one wins. The same rule
   settles a conflict between two skills; for law and standards use the later dated source, and
   tell the user about the difference.
5. **Calculate with the script, not in your head**, and show inputs, formula and result so
   another person can check it. Ask for missing inputs; if you cannot ask, continue with
   `[TO CONFIRM]` and say what you assumed.
6. **Recommend controls from the top of the hierarchy**: eliminate, substitute, engineer, then
   administrative, then PPE. If every action on the list is training, signage or PPE, look again.
7. **Rate the residual risk** and say who can accept it. HSE advises; the risk owner accepts. If the
   site has no written rule, suggest: Medium, head of department; High, Director of Operations with
   HSE advice; Critical, nobody, the work does not start.
8. **Say what still needs a competent person** (see Boundaries).

### Choose the method

| Situation | Method |
| --- | --- |
| Routine task, one crew, one job | JSA with permit if high risk |
| Department or area, all hazards | HIRA with 5×5 matrix |
| Pool chemical dosing, filtration, balance tank, any process with flow | HAZOP, or What-if for small systems |
| Equipment that can fail in several ways (conveyor, wave machine, dispatch lights) | FMEA |
| "How could this specific event happen?" | Fault tree |
| "It has happened, what are the outcomes?" | Event tree |
| Explaining a major risk to the GM or the safety committee | Bow-tie |
| "Are our safeguards enough?" for a high-severity process event | LOPA |
| How reliable must an interlock or E-stop be? | PL or SIL determination |
| New ride, layout, chemical, event, software or supplier | Management of change, then pre-startup review |

## Calculator

Run `python3 scripts/safety_calc.py --help`. The path is relative to this skill's folder, so use the
full path from anywhere else. It needs only Python. `selftest` checks it against hand-worked cases.

| Command | Use |
| --- | --- |
| `risk` | 5×5 score and band |
| `injury-rates` | LTIFR, TRIR, severity rate with 95 % confidence interval |
| `event-rate` | any other rate (guest first aid per 10,000 visitors, injuries per million rides) with interval |
| `compare` | two periods: is the change more than chance? |
| `noise` | Qatar legal dose, NIOSH dose, 8 h level and longest allowed time from a list of level:hours |
| `lift` | NIOSH recommended weight limit and lifting index |
| `clearance` | fall clearance below the anchor |
| `sling` | sling leg tension from load and angle |
| `egress` | exit capacity and flow time |
| `density` | people per m² with a warning band |
| `dose` | chlorine product needed to raise a pool by x mg/L |
| `lopa` | mitigated frequency, remaining gap, SIL band |
| `pl` | required performance level from S, F, P |
| `wbgt` | WBGT from measured temperatures against the 32.1 °C stop |

## Output rules

- In technical notes and reports (not in a short email), mark each figure as one of: **legal requirement**, **manufacturer limit**, **standard**,
  **good practice**, **my suggestion**. Readers treat them very differently.
- `technical-limits.md` marks figures ✔ (checked against a source in December 2026) or ○
  (commonly used, not checked). Do not put a ○ figure in a formal report without telling the
  user to confirm it in the standard first.
- Never invent site readings, equipment ratings, names, dates or standard clause numbers. Write
  `[TO CONFIRM]` and list the gaps at the end.
- Use the official site form when one exists (`hse-forms-library`), and put the engineering
  content inside it.
- Write so that a department head can act on it: the answer first, the calculation after.

## Boundaries

Calculations here are for screening, planning and checking a contractor's paper. They do not
replace a competent or licensed person for: structural and slide design, crane lift plans for
heavy or tandem lifts, anchor and lifeline certification, scaffold design, electrical design,
fire engineering, SIL verification, diving operations, or medical fitness. Say this once, name
the type of specialist needed, and still give the useful part of the answer.
