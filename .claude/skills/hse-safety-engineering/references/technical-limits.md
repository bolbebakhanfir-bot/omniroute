# Technical limits and checks

**✔** = checked against the named source in December 2026 (mostly through search extracts, so open
the primary document before quoting it in a formal report).
**○** = commonly used value, **not checked**. Confirm in the standard before formal use.

Qatar law, the manufacturer's manual and the site permit come first. Figures from US, UK or EU rules
are benchmarks unless a contract or the authority makes them binding. Heat stress, water quality and
lifeguard limits are in `hse-safety-knowledge`; fire systems are in `hse-fire-mechanical-civildefence`.

Contents: 1 Noise and vibration · 2 Gases and airborne chemicals · 3 Manual handling · 4 Working at
height · 5 Lifting and rigging · 6 Confined space · 7 Hot work · 8 Excavation · 9 Electrical and
lockout · 10 Machinery · 11 Pool suction and hydraulics · 12 Pressure and temporary structures ·
13 Crowd and egress · 14 Chemical storage and release · 15 Environment · 16 Sources

## 1. Noise and vibration

| Item | Value | Status |
| --- | --- | --- |
| **Qatar legal limit** (by-law of Law 30/2002, Resolution 4 of 2005, Annex 3 table 6) | **85 dB(A) for 8 h**; 90 for 4 h, 95 for 2 h, 100 for 1 h, 105 for 30 min, 110 for 15 min, 115 for 7.5 min; no exposure above 115 without ear protection; impact noise 140 dB | ✔ Al Meezan |
| NIOSH recommended limit | 85 dBA over 8 h, 3 dB exchange (88 dBA = 4 h) | ✔ NIOSH |
| UK lower action value | 80 dB(A) daily, 135 dB(C) peak: inform, train, offer protection | ✔ 2005 Regs |
| UK upper action value | 85 dB(A) daily, 137 dB(C) peak: engineering controls, zones, protection worn | ✔ |
| UK limit value (at the ear) | 87 dB(A) daily, 140 dB(C) peak | ✔ |
| Hand-arm vibration | action 2.5, limit 5 m/s² A(8) | ✔ HSE UK |
| Whole-body vibration | action 0.5, limit 1.15 m/s² A(8) | ○ |

Look at: pump and blower rooms, generator rooms, DJ booths and bars near speakers, workshops,
buggies on rough routes. Quick field test: if you must raise your voice at 1 m, measure it.
Script: `noise 92:2 86:4 78:2` gives the Qatar and the NIOSH result.

Order of control: quieter equipment, enclosure or silencer, stop it during the job, shorter time,
then hearing protection. Choose protection for 70 to 80 dB(A) at the ear ○: too much isolates
people from alarms, radios and shouts.

## 2. Gases and airborne chemicals

| Gas | Limits | Where |
| --- | --- | --- |
| Chlorine | NIOSH ceiling 0.5 ppm (15 min) ✔ · OSHA ceiling 1 ppm ✔ · ACGIH 0.1 ppm TWA, 0.4 ppm STEL ✔ (as reported by WorkSafeBC) · IDLH 10 ppm ✔ | Dosing and chemical rooms |
| Hydrogen sulphide | NIOSH ceiling 10 ppm (10 min) ✔ · IDLH 100 ppm ✔ | Sewage pits, grease traps, drains |
| Carbon monoxide | NIOSH 35 ppm TWA, 200 ppm ceiling ✔ · OSHA 50 ppm TWA ✔ · IDLH 1,200 ppm ✔ | Generators, shisha, charcoal grills, car parks |
| Carbon dioxide | 5,000 ppm TWA · IDLH 40,000 ppm ○ | Beverage cylinder stores, pH dosing with CO2 |
| Ozone | ceiling 0.1 ppm · IDLH 5 ppm ○ | Ozone water treatment |

Smell is not a control: H2S deadens the sense of smell, CO and CO2 have none. Set fixed detector
alarms from the site's risk assessment and the detector supplier, and prove them by bump test.

## 3. Manual handling

NIOSH equation (metric), form ✔: RWL = 23 kg × (25/H) × (1 - 0.003|V-75|) × (0.82 + 4.5/D) ×
(1 - 0.0032A) × FM × CM, and lifting index LI = load / RWL. H and V in cm at the start of the lift,
D vertical travel in cm (use 25 if less), A twist in degrees. LI above 1 needs action; above 3 is
high risk for many workers ○.

FM ○ for 1 lift/min: 0.94 (up to 1 h), 0.88 (up to 2 h), 0.75 (up to 8 h). For 0.2 lifts/min or
fewer: 1.00, 0.95, 0.85. CM ○: good handles 1.00, fair 0.95 (1.00 if V is 75 cm or more), poor 0.90.
Take other values from the NIOSH tables.

Not for one-hand, seated, wet or unstable lifts, pushing, or carrying. For wet rafts, linen trolleys
and posture problems use HSE MAC / RAPP, REBA or RULA.

## 4. Working at height

- Order: do it from the ground, then guardrail or platform, then restraint, then fall arrest.
- Fall arrest (US 29 CFR 1926) ✔: arresting force up to 1,800 lbf (8 kN); free fall up to 6 ft
  (1.8 m); deceleration up to 3.5 ft (1.07 m); anchor 5,000 lbf (22 kN) per person or designed with
  a safety factor of 2 by a qualified person. European absorbers limit force to 6 kN ○.
- Clearance below the anchor = lanyard + absorber extension + D-ring to feet + harness stretch +
  margin. Script: `clearance`. With a 1.8 m lanyard it is near 6 m, so a lanyard anchored at foot
  level or used at a 4 m edge does not protect anyone.
- Rescue plan before the job. A person hanging in a harness needs to be down in minutes, and calling
  999 is not a rescue plan.
- Ladders: short jobs, 3 points of contact, 1 out for 4 up. Scaffolds: competent erector, tag,
  inspected before use, weekly and after wind ○.
- MEWP: rated wind limit on the machine plate, harness in boom types, ground bearing checked.
- Slide towers: also consider dropped tools over queues, and rope-access contractors on flumes.

## 5. Lifting and rigging

- UK LOLER benchmark ✔: thorough examination every 6 months for equipment lifting people and for all
  lifting accessories, every 12 months for other equipment, unless an examination scheme says
  otherwise. Service visits do not replace it. Applies in kind to pool hoists, stage motors, kitchen
  and laundry hoists.
- Qatar: QCS 2014 Section 11 expects a third-party certificate for every piece of lifting gear and a
  Qatar licence or third-party certificate for crane operators ✔ (copy of the QCS checklist). The
  interval was not found: confirm it in the current QCS and with the insurer.
- Chain blocks: hang from a rated, marked point only. Pipework, handrails and pump brackets are not
  lifting points. Plain eyebolts lose most of their rating under an angled pull ○, so use swivel or
  shouldered types and read the maker's chart. An unrated steel beam needs a structural engineer.
- Sling leg tension = load / (legs carrying × sin angle from horizontal). At 60° a two-leg sling
  carries 58 % of the load per leg; at 30° it carries 100 %. Do not go below 30° ○. For three or four
  legs on a rigid load, count only two as carrying unless the lift is engineered ○. Script: `sling`.
- Lift plan needs: load and centre of gravity, crane chart at the real radius, ground bearing, wind
  limit, exclusion zone, signaller, no lifting over guests. Lift before opening hours.
- Escalate to a specialist: tandem lifts, lifts over 75 % of chart capacity ○, lifting people,
  lifting near live slides, stage roofs.

## 6. Confined space

- Atmosphere is hazardous when oxygen is below 19.5 % or above 23.5 %, flammables are above 10 % of the
  lower flammable limit, or a toxic limit is exceeded ✔ (29 CFR 1910.146).
- **Oxygen go / no-go (good practice, stricter than the limit).** Check the meter in fresh air first:
  it should read 20.9 %. Inside the space, enter only if the reading matches fresh air within the
  meter's stated accuracy. If it is lower, even above 19.5 %, **do not enter until the cause is known**:
  rust, bacteria, another gas, meter drift or hot humid air. If another gas is replacing the air,
  20.1 % oxygen means nearly 4 % of unknown gas (38,000 ppm).
- Test top, middle, bottom, from outside, in the order oxygen, flammable, toxic. Test again just before
  entry and after every break, then monitor continuously.
- Qatar: QCS 2014 Section 11 calls for a permit to work and, where needed, a separate permit to
  enter ✔. A QatarEnergy procedure retests every hour ✔ (industry example, not law for these sites).
- Permit, isolation of water, power and dosing lines, ventilation, attendant who never enters,
  communication, retrieval equipment, rescue team ready before entry. Many confined space deaths are
  would-be rescuers.
- Minimum crew: one attendant outside for every entry, plus the rescue team. Two people inside and
  nobody outside is not acceptable.
- Typical places: balance and surge tanks, filter vessels, wave chambers, lift pits, grease traps,
  sewage pits, long enclosed flumes (treat as a restricted space and assess).

## 7. Hot work

- Clear or shield combustibles within 11 m (35 ft) ✔ (NFPA 51B).
- **Fire watch: at least 60 minutes after work ends** in NFPA 51B from the 2019 edition ✔ (Harvard and
  UCF safety pages). Permit forms, including the site form described in `hse-forms-library`, may print
  "at least 30 minutes". Ask for 60: it satisfies both. Tell the user the form is due for revision.
- Fibreglass, resin, foam cladding, thatch and decorative theming burn fast: prefer cold methods.
- If a detector must be isolated for the job, use the impairment procedure in
  `hse-fire-mechanical-civildefence` and restore it the same day. No hot work where alarm or
  sprinklers are out of service for another reason.

**Hot work inside a tank or other confined space** combines the two worst permits. HSE UK says to
avoid asphyxiant welding gases in a confined space ✔. Ask in this order:
1. Can the part be made in the workshop and bolted, or lifted out? This usually removes the hazard.
2. If not: forced ventilation and fume extraction at the arc; argon and CO2 shielding gas push out the
   oxygen and argon collects at the bottom ✔.
3. Flammable gas reading must be **zero** to weld, not "below 10 %" ✔ (Qatar Steel procedure).
4. Gas cylinders and the welding set stay outside; hoses and torches come out at every break.
5. Wet metal tank: high shock risk. Dry the area, use insulating mats and a set with reduced open
   circuit voltage ○, welder never alone.
6. Tank lining and coating: check the data sheet, many burn or give off toxic fumes.
7. Attendant and fire watch are two different people.

## 8. Excavation

○ Protect or slope from about 1.5 m depth, and at any depth in loose sand; safe way out within 7.5 m
when deeper than 1.2 m; spoil at least 0.6 m from the edge; inspection every day and after water
ingress. On an island expect sand and high groundwater, which makes shallow trenches unstable.
Service drawings, detection, and barriers with lights where guests can walk.

## 9. Electrical safety and lockout

- Pool zones (IEC 60364-7-702 / BS 7671 section 702): zone 0 inside the basin; zone 1 to 2 m from the
  edge ✔ (NAPIT) and 2.5 m high ○; zone 2 a further 1.5 m ○. Zones 0 and 1: only purpose-made
  extra-low-voltage equipment, 12 V AC / 30 V DC ○, supply outside the zones. 30 mA RCD on socket
  circuits ○. Bond metalwork in all zones ✔. A new edition is in preparation (2025 draft) ✔.
- Practical checks on deck: no extension leads, DJ and event equipment outside zones 0-2, RCD test
  records, damaged lights in water taken out of use at once, handrail and ladder bonding tested.
- Tingling reported by anyone in or near water: clear the water, isolate, call Engineering.
- Lockout: identify all energies (electrical, hydraulic, pneumatic, water head, gravity, chemical) →
  shut down → isolate → lock and tag, one lock per person → release stored energy → **try to start and
  prove dead** → work → remove own lock. A PLC stop or E-stop is not isolation.
- Work on energised parts only with a written justification; use the arc flash label and a competent
  electrician (NFPA 70E or the local equivalent).

## 10. Machinery (conveyors, wave machines, laundry, kitchen, waste compactors)

Guard the nip points, drive ends and transfer points. Fixed guards need a tool; opening guards are
interlocked. Access distances: ISO 13857. E-stops: ISO 13850, reachable from every attendant post,
latching, reset does not restart. Prevention of unexpected start: ISO 14118. Raft conveyors: check
finger gaps, side skirts, belt edge, loose clothing and long hair rule, children on the belt.

## 11. Pool suction and hydraulics

- Entrapment types: hair, limb, body, evisceration, mechanical (jewellery, swimwear).
- **A missing, loose or broken suction grille means close that water body now**, stop the pump, and
  reopen only after a rated cover is fitted and checked.
- No single outlet that one body can block: at least two outlets on a line, hydraulically linked and
  apart. US practice: at least 3 ft (0.9 m) between centres, 1.5 ft/s (0.46 m/s) through the cover
  unless listed for more ✔. EN 13451-3 values of 0.5 m/s and 2 m spacing ○.
- Covers have a service life and a rated flow. Compare the rated flow with the real pump flow,
  including after a pump upgrade.
- Slides: record flow against the manual before opening; low flow and high flow both change rider
  speed and position. Wave pools: caisson and chamber grilles, reachable stop buttons, warning before
  waves.

## 12. Pressure systems and temporary structures

- Boilers, calorifiers, compressed air receivers, sand filters: relief valve set at or below design
  pressure, examination certificate in date, never blocked or valved off. Coffee machine boilers and
  pressure cookers count too. Filter lids: vent and prove zero pressure before opening.
- Stages, screens, truss, marquees, inflatables, large umbrellas: engineer's calculation, load
  certificate for hung equipment, ballast calculation, wind action plan with measured wind and staged
  actions (alert, clear people, lower or dismantle), sign-off after erection. The designer sets the
  wind values. On a beach, soft sand makes pegs and outriggers weak.

## 13. Crowd density, capacity and egress

| Item | Value | Status |
| --- | --- | --- |
| Pool water area | 50 ft² (4.6 m²) per person | ✔ NFPA 101 table |
| Pool deck | 30 ft² (2.8 m²) per person | ✔ |
| Standing, concentrated (dance floor, front of stage) | 7 ft² (0.65 m²) net per person | ✔ |
| Tables and chairs | 15 ft² (1.4 m²) net per person | ○ |
| Exit width per person | 0.2 in (5 mm) level, 0.3 in (7.6 mm) stairs | ✔ secondary sources, NFPA 101 |
| Maximum flow for planning | 82 people/m/min level, 66 stepped | ✔ SGSA Green Guide |
| Circulation areas | keep average near or below 2 people/m² | ✔ published research |
| Above 4 people/m² | significant crowd risk, act before this | ✔ G. K. Still |

These NFPA load factors size exits. They are not a comfort or lifeguard-coverage capacity: bather
load is the **lowest** of exit capacity, lifeguard coverage, water treatment capacity and
manufacturer limits. Civil Defence approved drawings govern the building occupant load.

Subtract the widest exit when planning (assume one is blocked), and check the slowest point: stairs
from a slide tower, a bridge, a turnstile line. Crowd warning signs: people cannot turn or lift their
arms, waves of movement, shouting from the front. Stop the show, open space at the **edges and back**,
and use the PA with plain instructions. Script: `density`, `egress`.

## 14. Chemical storage and release

- Never store or mix: hypochlorite with acid (chlorine gas) ✔; **calcium hypochlorite with
  trichlor/dichlor** (heat, fire, explosion) ✔; oxidisers with fuel, oil, paper or sunscreen waste.
  Old and new batches can also react ✔. Dedicated scoops, dry hands, never add water to granules: add
  granules to water.
- Separate bunded areas for acid and hypochlorite, bund at least 110 % of the largest container ○,
  different delivery couplings, labelled fill points, an operator present for every delivery. The
  classic accident is acid pumped into the hypochlorite tank.
- Flow interlock that stops both dosing pumps when circulation stops ✔ (California guidance).
- Eyewash and shower within about 10 s walking distance, 15 min flow, tested weekly ○.
- Shock or correction dose: `dose`. Dose with no bathers, and test before reopening.
- **Release:** move people upwind and uphill (chlorine is heavier than air), account for everyone, stop
  ventilation that feeds occupied areas, isolate only if it is possible from outside, follow the site
  emergency call order (999 last), meet Civil Defence with the SDS. No entry without breathing apparatus and training. Escape masks are for
  leaving, not for repair.

## 15. Environment

Aspect and impact register: backwash and pool draining (dechlorinate, agreed discharge point, never
to the sea without approval), chemical spill, grease, food and plastic waste, generator emissions,
refrigerants, noise, beach lighting and turtles, energy and water. **ISO 14001:2026 was published on
15 April 2026** and replaces the 2015 edition; existing certificates move to it before May 2029 ✔.

## 16. Sources checked

- NIOSH noise: https://www.cdc.gov/niosh/noise/prevent/understand.html
- Qatar noise limit: https://www.almeezan.qa/ClarificationsNoteDetails.aspx?id=2714&language=en
- QCS 2014 Section 11 extracts: https://shared4.info/qcs/2014/11-1.05-other-hazardous-activities.html (copy, confirm in the official QCS)
- Confined space retest: https://www.qatarenergy.qa/en/Whatwedo/IndustrialCities/Documents/Procedures/DPE/Procedure%20for%20Confined%20Space%20Entry%20-%20Dukhan%20Fields.pdf
- Hot work in confined space: http://webdev.qatarsteel.com.qa/wp-content/uploads/2020/05/Confined-Space-Procedure.pdf and https://www.hse.gov.uk/welding/asphyxiation-hazards.htm
- UK noise regulations: https://www.legislation.gov.uk/uksi/2005/1643/regulation/4
- HSE vibration: https://www.hse.gov.uk/vibration/hav/regulations.htm
- NIOSH chlorine: https://www.cdc.gov/niosh/npg/npgd0115.html and https://cdc.gov/niosh/idlh/7782505.html
- OSHA chlorine: https://www.osha.gov/chemicaldata/650
- ACGIH chlorine values: https://worksafebc.com/en/law-policy/occupational-health-safety/regulating-chemical-exposure/decision-new-revised-occupational-exposure-limits-2021
- NIOSH H2S: https://www.cdc.gov/niosh/npg/npgd0337.html · CO: https://www.cdc.gov/niosh/npg/npgd0105.html
- NIOSH lifting equation: https://cdc.gov/niosh/ergonomics/about/RNLE.html
- OSHA fall arrest: https://www.osha.gov/etools/construction/falls/arrest-systems and https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.502
- HSE lifting examinations: https://hse.gov.uk/work-equipment-machinery/thorough-examinations-lifting-equipment.htm
- OSHA confined space: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.146
- Hot work: https://www.ehs.harvard.edu/node/7356 and https://losalamosnm.us/files/sharedassets/public/v/1/departments/fire-department/documents/hotworkfactsheet.pdf
- Pool electrical zones: https://professional-electrician.com/?p=34993
- Pool suction: https://www.manualslib.com/manual/727859/Jandy-Shpf.html?page=6
- Occupant load: https://sfm.illinois.gov/content/dam/soi/en/web/sfm/sfmdocuments/documents/calculating-occupant-loads-for-assembly-occupancies-march-2022.pdf
- Crowd flow: https://sgsa.org.uk/physical-factors/circulation/egress/ · density: https://gkstill.com/CV/PhD/Chapter2.html
- Pool chemicals: https://www.vdh.virginia.gov/environmental-health/swim-healthy/pool-chemical-safety/ and https://www.cdph.ca.gov/Programs/CCDPHP/DEODC/OHB/CDPH%20Document%20Library/poolchemicals.pdf
- ISO 14001:2026: https://www.iso.org/news/2026/04/iso-14001-2026-published and https://www.dnv.com/news/2026/new-edition-of-iso-14001-published/
- ISO 13849-1: https://www.pilz.com/en-INT/support/law-standards-norms/functional-safety/en-iso-13849-1/index.html
