#!/usr/bin/env python3
"""Screening calculations for HSE work. Standard library only.

Results are for planning and checking, not a substitute for a competent person's design.
Run `safety_calc.py selftest` after any change.
"""
import argparse
import math
import sys


def risk_band(likelihood, consequence):
    if not (1 <= likelihood <= 5 and 1 <= consequence <= 5):
        raise ValueError("likelihood and consequence must be 1 to 5")
    score = likelihood * consequence
    band = "Low" if score <= 4 else "Medium" if score <= 9 else "High" if score <= 16 else "Critical"
    return score, band


def poisson_interval(events, confidence=0.95):
    """Exact (Garwood) interval for a count."""
    if events < 0 or events != int(events):
        raise ValueError("events must be a whole number, 0 or more")
    events = int(events)
    tail = (1 - confidence) / 2

    def cdf(k, mean):
        if k < 0:
            return 0.0
        if mean == 0:
            return 1.0
        return sum(math.exp(i * math.log(mean) - mean - math.lgamma(i + 1)) for i in range(k + 1))

    def solve(k, target):  # cdf falls as the mean rises
        low, high = 0.0, events + 10 * math.sqrt(events + 1) + 20
        for _ in range(100):
            mid = (low + high) / 2
            low, high = (mid, high) if cdf(k, mid) > target else (low, mid)
        return (low + high) / 2

    return (0.0 if events == 0 else solve(events - 1, 1 - tail)), solve(events, tail)


def rate(events, exposure, per):
    if exposure <= 0:
        raise ValueError("exposure must be above 0")
    low, high = poisson_interval(events)
    return tuple(x * per / exposure for x in (events, low, high))


def worse(events_before, exposure_before, events_after, exposure_after):
    """Exact two-sided test that two periods have the same true rate. Returns the p value."""
    if min(exposure_before, exposure_after) <= 0 or min(events_before, events_after) < 0:
        raise ValueError("exposures above 0, events 0 or more")
    n = events_before + events_after
    share = exposure_after / (exposure_before + exposure_after)
    odds = [math.comb(n, k) * share ** k * (1 - share) ** (n - k) for k in range(n + 1)]
    return min(1.0, sum(p for p in odds if p <= odds[events_after] * (1 + 1e-9)))


def allowed_hours(level, exchange):
    """85 dBA for 8 h. Exchange 5 dB = Qatar by-law table, 3 dB = NIOSH."""
    return 8 / 2 ** ((level - 85) / exchange)


def noise(samples):
    """samples = [(dBA, hours)]. Returns Qatar dose %, NIOSH dose %, 8 h level."""
    if any(h <= 0 for _, h in samples) or sum(h for _, h in samples) > 24:
        raise ValueError("hours must be above 0 and total 24 or less")
    qatar, niosh = (100 * sum(h / allowed_hours(level, x) for level, h in samples) for x in (5, 3))
    level_8h = 10 * math.log10(sum(h * 10 ** (level / 10) for level, h in samples) / 8)
    return qatar, niosh, level_8h


def noise_sample(text):
    level, _, hours = text.partition(":")
    try:
        return float(level), float(hours)
    except ValueError:
        raise ValueError("write each noise sample as level:hours, for example 94:3") from None


def number(text):
    """Accept 41,000 as well as 41000."""
    return float(text.replace(",", ""))


def lifting(load, h, v, d, a, fm, cm):
    """NIOSH revised lifting equation, metric. Outside its limits the RWL is 0."""
    if min(load, h, v + 1, d + 1, a + 1) <= 0 or not (0 <= fm <= 1 and 0 < cm <= 1):
        raise ValueError("load and h must be above 0; v, d, a 0 or more; fm and cm from 0 to 1")
    if h > 63 or v > 175 or d > 175 or a > 135:
        return 0.0, math.inf
    rwl = 23 * min(1, 25 / h) * (1 - 0.003 * abs(v - 75))
    rwl *= min(1, 0.82 + 4.5 / max(d, 25)) * (1 - 0.0032 * a) * fm * cm
    return rwl, (load / rwl if rwl else math.inf)


def sling_tension(load, legs, angle):
    if load <= 0 or legs < 1 or not 0 < angle <= 90:
        raise ValueError("load above 0, at least 1 leg, angle 0 to 90 degrees from horizontal")
    return load / (legs * math.sin(math.radians(angle)))


def egress(people, level_m, stairs_m):
    """Capacity (NFPA 101 width factors) and flow time (Green Guide maximum rates)."""
    if people <= 0 or min(level_m, stairs_m) < 0 or level_m + stairs_m <= 0:
        raise ValueError("people above 0 and at least one exit width")
    parts = [(level_m, 5.0, 82), (stairs_m, 7.6, 66)]
    capacity = sum(int(width * 1000 / mm + 1e-9) for width, mm, _ in parts)
    minutes = people / sum(width * flow for width, _, flow in parts)
    return capacity, minutes


def chlorine_product(volume_m3, rise_mg_l, strength_percent):
    """kg of product. 1 mg/L in 1 m3 is 1 g of available chlorine; strength is % by weight."""
    if min(volume_m3, rise_mg_l) <= 0 or not 0 < strength_percent <= 100:
        raise ValueError("volume and rise above 0, strength 0 to 100 percent")
    return volume_m3 * rise_mg_l / 1000 / (strength_percent / 100)


def lopa(frequency, pfds, target):
    if frequency <= 0 or target <= 0 or any(not 0 < p <= 1 for p in pfds):
        raise ValueError("frequency and target above 0, each PFD from 0 to 1")
    mitigated = frequency * math.prod(pfds)
    gap = mitigated / target
    if gap <= 1 + 1e-9:
        need = "target met"
    elif gap <= 10:
        need = "gap up to 10: add or improve a layer"
    elif gap <= 100:
        need = "SIL 1 range"
    elif gap <= 1000:
        need = "SIL 2 range"
    else:
        need = "SIL 3 or above: redesign first, call a functional safety specialist"
    return mitigated, gap, need


PL = {(1, 1, 1): "a", (1, 1, 2): "b", (1, 2, 1): "b", (1, 2, 2): "c",
      (2, 1, 1): "c", (2, 1, 2): "d", (2, 2, 1): "d", (2, 2, 2): "e"}


def wbgt(natural_wet_bulb, globe, air=None):
    if air is None:  # indoors or no sun
        return 0.7 * natural_wet_bulb + 0.3 * globe
    return 0.7 * natural_wet_bulb + 0.2 * globe + 0.1 * air


def selftest():
    def near(got, want, tol):
        assert abs(got - want) <= tol, (got, want)

    assert [risk_band(*x)[1] for x in ((1, 4), (3, 3), (2, 5), (4, 4), (4, 5))] == [
        "Low", "Medium", "High", "High", "Critical"]
    # Published exact Poisson limits: 0 -> (0, 3.69), 1 -> (0.025, 5.57), 10 -> (4.80, 18.39)
    for n, low, high in ((0, 0, 3.689), (1, 0.0253, 5.572), (10, 4.795, 18.390)):
        got = poisson_interval(n)
        near(got[0], low, 0.001)
        near(got[1], high, 0.001)
    assert all(map(math.isfinite, poisson_interval(900)))
    near(rate(1, 170000, 1e6)[0], 5.88, 0.01)
    near(noise([(85, 8)])[0], 100, 1e-6)
    near(noise([(88, 4)])[1], 100, 1e-6)  # NIOSH example: 88 dBA for 4 h
    near(noise([(88, 4)])[2], 85, 0.02)
    for level, hours in ((90, 4), (95, 2), (100, 1), (105, 0.5), (110, 0.25), (115, 0.125)):
        near(allowed_hours(level, 5), hours, 1e-9)  # Qatar by-law table
    near(worse(0, 1000, 5, 1000), 0.0625, 1e-9)  # 2 x 0.5^5
    near(worse(0, 41000, 1, 41000), 1, 1e-9)
    near(worse(2, 500, 9, 500), 0.0654, 1e-4)  # binomial(11, 0.5), 134/2048
    assert number("41,000") == 41000 and noise_sample("94:3") == (94, 3)
    near(lifting(10, 25, 75, 25, 0, 1, 1)[0], 23, 1e-9)  # ideal lift = load constant
    # 23 x 0.625 x 0.85 x 0.91 x 0.904 = 10.05
    near(lifting(15, 40, 25, 50, 30, 1, 1)[0], 10.05, 0.01)
    assert lifting(10, 70, 75, 25, 0, 1, 1)[1] == math.inf
    near(sling_tension(1000, 2, 60), 577.35, 0.01)
    near(sling_tension(1000, 2, 30), 1000, 1e-6)
    assert egress(500, 2, 0)[0] == 400
    near(egress(820, 5, 0)[1], 2, 1e-9)
    near(chlorine_product(1000, 2, 10), 20, 1e-9)
    assert lopa(0.5, [0.1, 0.1], 1e-4)[2] == "SIL 1 range"
    assert lopa(0.01, [0.1], 1e-3)[2] == "target met"
    near(wbgt(28, 45, 40), 32.6, 1e-9)
    near(wbgt(28, 30), 28.6, 1e-9)
    for bad in (lambda: risk_band(0, 5), lambda: rate(1, 0, 1), lambda: sling_tension(1, 2, 0),
                lambda: lopa(1, [0], 1), lambda: noise_sample("94")):
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError("bad input was accepted")
    print("selftest passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def cmd(name, text, *flags):
        p = sub.add_parser(name, help=text, description=text.replace("%%", "%"))
        for flag, kind, note, *default in flags:
            p.add_argument(flag, type=kind, help=note,
                           **({"default": default[0]} if default else {"required": True}))
        return p

    cmd("selftest", "check the script against hand-worked cases")
    cmd("risk", "5x5 risk score", ("--l", int, "likelihood 1-5"), ("--c", int, "consequence 1-5"))
    cmd("injury-rates", "LTIFR, TRIR and severity rate with 95%% interval",
        ("--hours", number, "man-hours worked"), ("--lti", int, "lost time injuries"),
        ("--recordable", int, "all recordable injuries, LTIs included; leave out if unknown", None),
        ("--days-lost", number, "days lost; leave out if unknown", None))
    cmd("event-rate", "any other event rate with 95%% interval", ("--events", int, "count"),
        ("--exposure", number, "visitors, rides or hours"), ("--per", number, "for example 10000 or 1000000"))
    cmd("compare", "is the change between two periods more than chance?",
        ("--before", int, "events in the earlier period"), ("--exposure-before", number, "its hours or visitors"),
        ("--after", int, "events in the later period"), ("--exposure-after", number, "its hours or visitors"))
    sub.add_parser("noise", help="noise dose").add_argument("samples", nargs="+", metavar="dBA:hours")
    cmd("lift", "NIOSH lifting index", ("--load", float, "kg"), ("--h", float, "horizontal distance, cm"),
        ("--v", float, "start height of hands, cm"), ("--d", float, "vertical travel, cm"),
        ("--a", float, "twist, degrees"), ("--fm", float, "frequency multiplier from the NIOSH table"),
        ("--cm", float, "coupling multiplier: 1.0 good, 0.95 fair, 0.90 poor"))
    cmd("clearance", "fall clearance needed below the anchor, m", ("--lanyard", float, "lanyard length"),
        ("--absorber", float, "maximum absorber extension from the label"),
        ("--dring", float, "D-ring to feet", 1.5), ("--stretch", float, "harness stretch", 0.3),
        ("--margin", float, "safety margin", 1.0), ("--available", float, "height of anchor above obstacle", None))
    cmd("sling", "tension per sling leg", ("--load", float, "kg"),
        ("--legs", int, "legs that really carry load (use 2 for a rigid load on 3 or 4 legs)"),
        ("--angle", float, "degrees from horizontal"))
    cmd("egress", "exit capacity and flow time", ("--people", int, "people"),
        ("--level", float, "clear level exit width, m", 0.0), ("--stairs", float, "clear stair width, m", 0.0))
    cmd("density", "crowd density", ("--people", int, "people"), ("--area", float, "usable area, m2"))
    cmd("dose", "chlorine product needed", ("--volume", float, "m3"), ("--rise", float, "mg/L to add"),
        ("--strength", float, "available chlorine, %% by weight, from the label"))
    lp = cmd("lopa", "layer of protection check", ("--freq", float, "initiating events per year"),
             ("--target", float, "tolerable frequency per year"))
    lp.add_argument("--pfd", type=float, nargs="*", default=[], help="one value per independent layer")
    cmd("pl", "required performance level", ("--s", int, "1 slight, 2 serious"),
        ("--f", int, "1 seldom, 2 frequent"), ("--p", int, "1 avoidable, 2 scarcely"))
    cmd("wbgt", "WBGT", ("--nwb", float, "natural wet bulb, C"), ("--globe", float, "globe, C"),
        ("--air", float, "dry bulb, C; leave out indoors or without sun", None))
    a = parser.parse_args()

    if a.cmd == "selftest":
        selftest()
    elif a.cmd == "risk":
        print("Score %d: %s" % risk_band(a.l, a.c))
    elif a.cmd == "injury-rates":
        print("LTIFR %.2f per 1,000,000 h (95%% interval %.2f to %.2f)" % rate(a.lti, a.hours, 1e6))
        if a.recordable is None:
            print("TRIR not calculated: number of recordable cases not given")
        elif a.recordable < a.lti:
            raise ValueError("recordable cases must include the LTIs")
        else:
            print("TRIR  %.2f per 200,000 h (95%% interval %.2f to %.2f)" % rate(a.recordable, a.hours, 2e5))
        if a.days_lost is not None:
            print("Severity rate %.2f days lost per 200,000 h" % (a.days_lost * 2e5 / a.hours))
    elif a.cmd == "compare":
        p = worse(a.before, a.exposure_before, a.after, a.exposure_after)
        direction = "higher" if a.after / a.exposure_after > a.before / a.exposure_before else "lower or equal"
        print("Later rate is %s, p = %.2f: %s" % (direction, p, "a real change is likely, look for the cause"
              if p < 0.05 else "chance alone can explain it. This does not prove that nothing changed"))
    elif a.cmd == "event-rate":
        print("Rate %.3g (95%% interval %.3g to %.3g)" % rate(a.events, a.exposure, a.per))
    elif a.cmd == "noise":
        samples = [noise_sample(s) for s in a.samples]
        qatar, niosh, level = noise(samples)
        level = round(level, 1)
        band = ("above the UK 87 limit value (as measured, without hearing protection)" if level > 87
                else "at or above the 85 upper action value" if level >= 85
                else "at or above the 80 lower action value" if level >= 80 else "below 80")
        print("Qatar by-law dose %.0f%%: %s" % (qatar, "OVER the legal limit" if qatar > 100.05 else "not above the legal limit"))
        print("NIOSH dose %.0f%%, 8 h level %.1f dBA: %s" % (niosh, level, band))
        for reading, _ in samples:
            if reading > 85:
                print("At %g dBA the longest time is %.2f h (Qatar by-law) or %.2f h (NIOSH, stricter)"
                      % (reading, allowed_hours(reading, 5), allowed_hours(reading, 3)))
    elif a.cmd == "lift":
        rwl, index = lifting(a.load, a.h, a.v, a.d, a.a, a.fm, a.cm)
        verdict = "within the limit" if index <= 1 else "above 1, redesign the lift" if index <= 3 else "above 3, high risk, stop and redesign"
        print("Recommended weight limit %.1f kg, lifting index %.2f: %s" % (rwl, index, verdict))
    elif a.cmd == "clearance":
        parts = (a.lanyard, a.absorber, a.dring, a.stretch, a.margin)
        if min(parts) < 0:
            raise ValueError("lengths must be 0 or more")
        need = sum(parts)
        print("Clearance needed below the anchor: %.2f m" % need)
        if a.available is not None:
            print("Available %.2f m: %s" % (a.available, "enough" if a.available >= need else "NOT ENOUGH, do not use this system"))
    elif a.cmd == "sling":
        tension = sling_tension(a.load, a.legs, a.angle)
        print("Tension per leg %.0f kg, inward pull %.0f kg" % (tension, tension * math.cos(math.radians(a.angle))))
        if a.angle <= 30:
            print("Angle too flat (common limit is 30 degrees, confirm in the rigging standard). At 60 degrees: %.0f kg per leg"
                  % sling_tension(a.load, a.legs, 60))
    elif a.cmd == "egress":
        capacity, minutes = egress(a.people, a.level, a.stairs)
        print("Exit capacity %d people: %s" % (capacity, "enough" if capacity >= a.people else "NOT ENOUGH for %d" % a.people))
        print("Flow time through the exits %.1f min at maximum flow (add alarm, reaction and walking time)" % minutes)
        print("Assumes the level and stair widths are separate exits. If one leads to the other, use the narrower.")
    elif a.cmd == "density":
        if a.area <= 0 or a.people < 0:
            raise ValueError("area above 0, people 0 or more")
        value = a.people / a.area
        print("%.2f people/m2: %s" % (value, "significant crowd risk, reduce now" if value > 4
              else "crowded, control the inflow" if value > 2 else "normal circulation range"))
    elif a.cmd == "dose":
        print("Product needed %.2f kg (screening value: demand, sunlight and product age change it; test before reopening)"
              % chlorine_product(a.volume, a.rise, a.strength))
    elif a.cmd == "lopa":
        print("Mitigated frequency %.2g per year, %.3g times the target: %s" % lopa(a.freq, a.pfd, a.target))
    elif a.cmd == "pl":
        if (a.s, a.f, a.p) not in PL:
            raise ValueError("s, f and p must each be 1 or 2")
        print("Required performance level: PL %s" % PL[a.s, a.f, a.p])
    elif a.cmd == "wbgt":
        value = wbgt(a.nwb, a.globe, a.air)
        print("WBGT %.1f C: %s" % (value, "above 32.1, STOP outdoor work (Qatar MD 17/2021)" if value > 32.1
              else "not above the 32.1 legal stop; also check the ISO 7243 limit for the work level"))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        sys.exit("Input error: %s" % error)
