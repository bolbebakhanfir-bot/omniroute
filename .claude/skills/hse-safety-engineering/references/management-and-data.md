# Management system, competence, KPI statistics and cost-benefit

## 1. ISO 45001 gap check (evidence to ask for)

| Clause | Question | Good evidence here |
| --- | --- | --- |
| 4 Context | Who is affected and what do they expect? | Scope covers park, hotel, beach club, contractors, guests as affected parties |
| 5 Leadership and participation | Do leaders act, do workers have a voice? | GM walk records, lifeguards on the committee, stop-work examples |
| 6.1.2 Hazards | Is hazard identification ongoing, including change and events? | HIRA dates, event assessments, MOC log |
| 6.1.3 Legal | Is there a legal register, and is it used? | Register with owner, review date, evidence |
| 6.2 Objectives | Measurable, resourced, tracked? | KPI plan with owners |
| 7.2 Competence | Can you prove each person is competent for the post they hold today? | Matrix matched to the roster, not only certificates |
| 7.4 / 7.5 Communication, documents | Current version in use at the point of work? | Sample a procedure at a slide top |
| 8.1.2 Controls | Is the hierarchy used? | Engineering actions, not only training |
| 8.1.3 Change | Are changes assessed before they happen? | MOC with approval dates before start dates |
| 8.1.4 Contractors | Selected and supervised on safety? | Prequalification, permits, spot checks |
| 8.2 Emergency | Planned, tested, improved? | Drill timings and closed actions |
| 9.1.2 Compliance | Is legal compliance evaluated? | Completed evaluation, not just the list |
| 9.2 / 9.3 Audit, review | Do results change anything? | Management review decisions with money or people attached |
| 10.2 Incidents | Do causes get fixed and checked? | CAPA effectiveness checks |

Write findings as: requirement · evidence seen (document, place, date) · gap · risk · grade (major,
minor, observation). Sample across shifts, sites and contractors. Follow one item end to end (one
hot work permit from request to close-out) because this shows more than fifty checklist ticks.

ISO 14001 uses the same clause structure, so the audit can be combined. Current edition: 2026.

## 2. Legal register

Columns: law or decision · article · what it requires in plain words · where it applies · owner ·
evidence · last evaluated · status. Start from the Qatar table in `hse-safety-knowledge`, and link
each line to a record. Verify each entry with the official text; do not cite from memory.

**Changes found in December 2026.** These are newer than the `hse-safety-knowledge` pack:

| Change | What to do |
| --- | --- |
| EN 1069-1:2026 replaces EN 1069-1:2017+A1:2019 (BSI and NEN list it as current). Status of Part 2 not confirmed | Cite the 2026 edition for new slides; ask the inspection body how it treats existing ones |
| ISO 14001:2026 published 15 April 2026 | Plan the transition before May 2029 |
| Qatar Law No. 9 of 2026 amends the Labour Law: professional licensing for designated trades (new Art. 23 bis), power to suspend an employer's transactions (Art. 146 bis). Sources disagree on the start date (1 or 25 July 2026), and none mentions a change to Art. 108 injury reporting | Ask HR or Legal for the official text; check licences of contractor trades |

Sources: https://www.nen.nl/en/nen-en-1069-1-2026-en-355024 ·
https://www.iso.org/news/2026/04/iso-14001-2026-published ·
https://www.dentons.com/en/insights/alerts/2026/july/6/qatar-introduces-key-amendments-to-the-labour-law ·
https://qatarlaw.com/news/qatar-labour-law-amendments-introduce-professional-licensing-formal-part-time-freelance-rules-longer-non-compete-periods

## 3. Contractor control

Prequalify (records, licences, insurance, similar work) → scope and risk assessment review → induct →
permit → supervise, with more checks at the start → close out → score performance. When reviewing a
method statement, check that it describes **this** site and job, names the supervisor, matches the
equipment that arrived, covers guests nearby, and has a rescue plan where needed. Send it back with
numbered comments, each saying what to change. Check for what is **missing** first: isolation, attendant,
rescue, ventilation, names and certificates are left out more often than they are wrong. Then list
which permits the job needs (general, hot work, height, confined space) from `hse-forms-library`.

## 4. Safety engineer competence map

Use it for gap analysis, a development plan or a job description. Rate 1 aware, 2 works with help,
3 works alone, 4 teaches others.

Law and standards · risk analysis · incident investigation · fire and life safety · ride and slide
safety · aquatic safety · water treatment and chemicals · occupational hygiene · ergonomics · high-risk
work and permits · electrical and machinery safety · structures and temporary works · crowd and event
safety · emergency and crisis management · environment · contractor management · audit · data and KPI ·
training delivery · leadership and communication · digital tools.

Recognised routes to ask about: NEBOSH, IOSH, ISO 45001 lead auditor, BCSP (ASP, CSP), IAAPA and WWA
safety programmes, pool plant operator, lifeguard instructor or auditor. Check validity and local
recognition before recommending a course.

## 5. KPI statistics: is the change real?

Injury counts at one site are small, so most month-to-month movement is chance.

- **Always give the count with the rate**: "1 LTI, LTIFR 5.9", not "LTIFR up 100 %".
- **Give the interval** (script `injury-rates` or `event-rate`). One LTI in 170,000 hours is a rate of 5.9 per million
  hours, but the data fit anything from about 0.1 to 33. That is not a trend.
- **Zero is not proof of safety.** With 0 events, the upper 95 % limit is about 3.7 / exposure
  (two-sided). Say how large the exposure was.
- **"Are we getting worse?"** Run `compare` with the events and exposure of two periods of similar
  length and season. One month against another almost never shows anything; use at least a quarter,
  better 12 months. "Chance can explain it" is not the same as "nothing changed".
- Compare **rolling 12 months**, or use a u-chart: limits = ū ± 3√(ū / n), with n the exposure of each
  period. Investigate a point outside the limits or eight in a row on one side.
- Check the denominator first. A changed man-hours basis moves LTIFR more than any safety programme.
  For these sites read `meryal-kpi-clinic-heat-reporting` before using any man-hours figure.
- Rising near-miss and observation counts usually mean better reporting. Read them with severity and
  with closure rate.
- Seasonality: compare July with last July, and normalise by visitors or rides.
- Never remove, reclassify or delay a case to improve a figure. Note any reclassification openly.
- Include serious-potential events (what could credibly have killed someone), even with no injury. They
  predict the next serious injury better than first aid counts do.

## 6. Cost-benefit for a budget request

1. Present the risk and the legal position first. Life safety and legal duties are not optional
   because the payback is slow.
2. Cost of doing nothing: medical, claims, closure days × daily ride revenue, overtime, replacement,
   investigation time, reputation. Use the site's own figures; leave `[TO CONFIRM]` where unknown.
3. Expected yearly loss = frequency × average cost. Benefit = the reduction in it.
4. Offer two or three options with cost, risk after, lead time, and one recommendation.
5. State the assumption that matters most, and what would change the answer.

## 7. Deliverables this skill can prepare

Technical risk assessment · HAZOP or FMEA worksheet · bow-tie for one major risk · LOPA note · MOC and
PSSR form · method statement review · lift or height work check · confined space entry and rescue plan ·
noise survey report · capacity and egress note · chemical compatibility plan · audit report · legal
register · KPI trend note · business case. Use the site's official form first when there is one.
