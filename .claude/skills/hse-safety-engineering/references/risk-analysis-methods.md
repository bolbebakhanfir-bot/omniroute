# Risk analysis methods, with water park and hotel examples

Contents: 1 HIRA and JSA · 2 What-if · 3 HAZOP · 4 FMEA · 5 Fault tree · 6 Event tree and bow-tie ·
7 LOPA · 8 Safety functions (PL / SIL) · 9 ALARP · 10 Management of change and pre-startup review ·
11 Human factors · 12 Quality check

All probabilities in the examples are **illustrations, not site data**. Replace them.

Reference standards (check the current edition): ISO 31000, IEC 31010 (technique selection),
IEC 61882 (HAZOP), IEC 60812 (FMEA), IEC 61025 (fault tree), IEC 62502 (event tree), ISO 12100
(machinery risk assessment), ISO 13849-1 and IEC 62061 (machinery safety functions), IEC 61508 and
IEC 61511 (SIL).

## 1. HIRA and JSA

**HIRA** covers an area or department. Columns: activity · hazard · who may be harmed (guest,
child, staff, contractor) · existing controls · L · C · risk · extra controls (with hierarchy
level) · owner · date · residual L, C, risk.

Bands used by the `hse-manager` agent: Low 1-4, Medium 5-9, High 10-16, Critical 20-25. If the
user's form prints other bands, use the form's.

**JSA** covers one job. Break it into 6 to 12 steps in the order the crew does them, then hazard
and control per step. Write it with the crew at the place of work. A JSA written at a desk lists
the job as imagined, not as done.

Common mistakes to correct: rating with controls already counted in the initial score; the same
"slip, trip, fall" line for every step; residual severity reduced by PPE or signs (controls
usually cut likelihood, not severity); no rescue step for height or confined space.

## 2. What-if

Small team, one hour, for simple systems and events. Ask "what if...?" and record consequence,
safeguard, action. Starter list: power fails, pump stops, wrong chemical delivered, attendant
leaves the post, radio fails, wind rises, a child is separated, twice the expected crowd arrives,
the contractor finishes late, the ambulance cannot reach the gate.

## 3. HAZOP

Use for pool filtration and dosing, balance tanks, LPG, generator fuel. Split the system into nodes
(for example: acid day tank to injection point). For each node state the design intent, then
combine guide word and parameter.

Guide words: No, More, Less, Reverse, As well as, Part of, Other than, Early, Late.
Parameters: flow, pressure, level, temperature, concentration, time, sequence.

Worked line, the most important one in any pool plant room:

| Node | Deviation | Cause | Consequence | Safeguards | Action |
| --- | --- | --- | --- | --- | --- |
| Hypochlorite and acid injection | **No** recirculation flow, dosing continues | Circulation pump trips, valve closed, backwash | Acid and hypochlorite mix in the pipe; chlorine gas pushed into the pool when flow returns | Flow interlock stops both dosing pumps; injection points well apart; gas detector | Prove the interlock by test, with a record; restart procedure with bathers out of the water |

## 4. FMEA

Per component: function, failure mode, effect, cause, detection, then S × O × D (1-10 each) = RPN.
Do not rank by RPN alone. Any failure with severity 9 or 10 needs an action whatever the RPN,
because a rare, well-detected fatal failure can score lower than a frequent nuisance.

Example (raft conveyor): belt fails to stop on E-stop · rider or attendant drawn in · stuck
contactor · found only on test · action: monitored redundant contactors and a recorded daily test.

## 5. Fault tree

Start from one precise top event ("rider hit by the next rider in the run-out"), and work down.
AND gate: multiply probabilities. OR gate: 1 - (1-p1)(1-p2)..., about the sum when small.

```
Rider struck in run-out
└─ AND
   ├─ First rider still in run-out
   └─ OR  Next rider dispatched too early
      ├─ Attendant dispatches without confirmation
      └─ Signal shows clear when it is not clear
```

Look for single-item cut sets (one failure alone causes the event) and for common causes (one
power supply feeding both the signal and the radio). Independence is the assumption that fails
most often, so state it.

## 6. Event tree and bow-tie

**Event tree:** from an initiating event (swimmer in difficulty in the wave pool) branch on each
barrier in time order: recognised within 10 s, waves stopped, reached within 20 s, effective
CPR/AED. It shows which barrier buys the most.

**Bow-tie:** threats on the left, top event in the middle, consequences on the right, barriers on
each line. For every barrier write: type (hardware or human), owner, how it is checked, and what
degrades it. A barrier without an owner and a check does not count as a barrier. Best format for
the GM and the safety committee because it turns a risk into a list of things to keep healthy.

Six major risks worth a bow-tie in this business: drowning, slide or raft collision and ejection,
chlorine gas release, suction entrapment, fire in a high-occupancy building or tower, crowd crush
at an event or slide tower queue.

## 7. LOPA

For one high-consequence scenario at a time:

mitigated frequency = initiating event frequency × PFD of each independent protection layer

A layer counts only if it is **independent** of the cause and of the other layers, **able on its own**
to stop the event, and **auditable**. Two operators in the same room are not two layers. A sensor
shared by control and trip is one layer.

Screening PFDs in common use (○, confirm in the CCPS tables before formal use): trained person
responding to an alarm with enough time 0.1; basic control system 0.1; relief device 0.01.

Target frequency is a company decision. Ask for it; do not choose it for them. Then run
`safety_calc.py lopa --freq 0.5 --pfd 0.1 0.1 --target 1e-4`.

## 8. Safety functions, interlocks and E-stops

List every safety function on rides and plant: wave machine stop, conveyor stop, dispatch
permission, pump low-flow trip, dosing flow interlock, gate interlock.

Required performance level (ISO 13849-1 risk graph):
- S1 slight / S2 serious or fatal
- F1 seldom or short exposure / F2 frequent or long
- P1 avoidance possible / P2 scarcely possible

S1F1P1 a · S1F1P2 b · S1F2P1 b · S1F2P2 c · S2F1P1 c · S2F1P2 d · S2F2P1 d · S2F2P2 e

PL d is broadly comparable with SIL 2, PL e with SIL 3. Transition to the 2023 edition: the EU
presumption for the 2015 edition ends 15 May 2027 ✔ (Pilz). The manufacturer or a functional safety
engineer verifies the achieved level.

HSE checks that need no software: does each E-stop work and latch; does reset alone restart the
machine (it must not); does loss of power or signal go to the safe state; is any bypass key
controlled and logged; when was each interlock last proved by a real test.

## 9. ALARP

A risk is as low as reasonably practicable when the cost, time and trouble of the next control is
grossly disproportionate to the benefit. To show it: list the options from the hierarchy, state
which are adopted, and for each rejected one give the reason in numbers. "Too expensive" without a
figure is not a demonstration. Good practice from the standard is the starting point, not the end.

## 10. Management of change and pre-startup safety review

**Trigger MOC for** new or modified ride, changed dispatch interval or rider rule, non-original spare
part, new pool chemical or supplier, control software change, reduced staffing pattern, temporary
event layout, changed evacuation route. Most serious ride failures have an unmanaged change behind
them.

MOC record: what changes and why · temporary or permanent (with end date) · hazards introduced ·
who was consulted (manufacturer, Engineering, Operations, HSE, Civil Defence where approval may be
affected) · documents, drawings and training to update · approval · close-out check.

**PSSR before first use:** built as designed · defects closed or accepted in writing · safety
functions tested with records · procedures and emergency plan issued · staff trained and signed
off · signage in place · rescue drill done · permits and certificates valid · authority to open
signed.

## 11. Human factors

Design for the person on the worst day: end of shift, 40 °C, noisy, second language. Check
workload and vigilance, shift length, display and signal clarity, similar-looking chemical
containers, and whether the rule can be followed at peak queue. For a repeated "human error",
ask what made the action sensible at that time, and fix that. Screening tools: HEART, SPAR-H.

## 12. Quality check before issuing any assessment

- Is the worst credible case for a child included?
- Is there at least one engineering control for each High or Critical risk, or a stated reason?
- Do the controls exist today? Mark planned ones as planned, with a date.
- Is emergency response and rescue covered?
- Who reviewed it from the shop floor, and when is it reviewed again (change, incident, yearly)?
