#!/usr/bin/env python3
"""An independent signal monitor watching EoSim's TrafficSimulator.

The monitor knows only the published signal map, one sample per tick. It does
not import the simulator's own conflict table: the table below is written here
from the intersection (two crossing roads, one all-way pedestrian phase).

usage: python3 2026-12-29-traffic-monitor-walk.py <path to an EoSim checkout>

Checks: conflicting GO, GO dropped without its clearance, clearance shorter
than configured, a yellow that never had a green, and vehicle starvation.

Signed: av_grogu"""
import random
import sys

sys.path.insert(0, sys.argv[1])
from eosim.engine.native.simulators.traffic import TrafficSimulator  # noqa: E402

VEH = ("north", "south", "east", "west")
CONFLICT = [(a, b) for a in ("north", "south") for b in ("east", "west")]
CONFLICT += [(a, "pedestrian") for a in VEH]
GO = {"green", "walk"}


class VM:
    def __init__(self):
        self.peripherals = {}

    def add_peripheral(self, name, dev):
        self.peripherals[name] = dev


class Monitor:
    def __init__(self, yellow, ped_clear):
        self.need = {"yellow": yellow, "flashing_dont_walk": ped_clear}
        self.prev, self.run, self.before = {}, {}, {}
        self.faults, self.t = {}, 0
        self.greens = dict.fromkeys(VEH, 0)

    def fault(self, kind, ch):
        self.faults.setdefault(kind, []).append((self.t, ch))

    def sample(self, sig):
        self.t += 1
        for a, b in CONFLICT:
            if sig[a] in GO and sig[b] in GO:
                self.fault("conflicting go", a + "/" + b)
        flash = any("flashing_" in sig[c] and c != "pedestrian" for c in VEH)
        for ch, now in sig.items():
            if now == "green":
                self.greens[ch] += 1
            old = self.prev.get(ch)
            if now == old:
                self.run[ch] += 1
                continue
            # Dropping into flash is what a cabinet does on a fault: not a fault itself.
            if old is not None and not flash:
                if old == "green" and now != "yellow":
                    self.fault("green dropped with no yellow", ch)
                if old == "walk" and now != "flashing_dont_walk":
                    self.fault("walk dropped with no clearance", ch)
                if old in self.need and self.run[ch] < self.need[old]:
                    self.fault("short " + old, ch)
                if now == "yellow" and old != "green":
                    self.fault("yellow with no green before it", ch)
            self.prev[ch], self.run[ch] = now, 1


def walk(name, ticks, drive, setup=None):
    sim = TrafficSimulator(VM())
    sim.setup()
    if setup:
        setup(sim)
    mon = Monitor(3, 4)
    for t in range(ticks):
        drive(sim, t)
        sim.tick()
        mon.sample(sim.state["signals"])
    print("%-46s greens ns=%d ew=%d" % (name, mon.greens["north"], mon.greens["east"]))
    for kind, hits in sorted(mon.faults.items()):
        print("    %-34s %5d  first %s" % (kind, len(hits), hits[0]))
    return mon


def nothing(sim, t):
    pass


def one_press(at):
    return lambda sim, t: sim.request_pedestrian() if t == at else None


def main():
    random.seed(20261229)
    print("ticks are treated as seconds\n")
    walk("no input, 1000 ticks", 1000, nothing)
    for s in TrafficSimulator.SCENARIOS:
        walk("scenario " + s, 1000, nothing, lambda sim, s=s: sim.load_scenario(s))
    walk("button once at tick 10", 200, one_press(10))
    walk("button once in the all-red (tick 34)", 200, one_press(34))
    walk("button pressed every 20 ticks", 1000,
         lambda sim, t: sim.request_pedestrian() if t % 20 == 0 else None)
    walk("button stuck down", 1000, lambda sim, t: sim.request_pedestrian())
    walk("emergency ns at tick 10, clears at 30", 200,
         lambda sim, t: sim.request_emergency("ns") if t == 10 else
         sim.clear_emergency() if t == 30 else None)
    walk("emergency ew at tick 10, clears at 30", 200,
         lambda sim, t: sim.request_emergency("ew") if t == 10 else
         sim.clear_emergency() if t == 30 else None)
    walk("yellow configured to 0", 200, nothing,
         lambda sim: sim.state.update(yellow_time_s=0))
    walk("fault set at 10, cleared at 40", 200,
         lambda sim, t: sim.state.update(fault_active=t in range(10, 40)))

    def fuzz(sim, t):
        r = random.random()
        if r < .02:
            sim.request_emergency(random.choice(("ns", "ew")))
        elif r < .05:
            sim.clear_emergency()
        elif r < .08:
            sim.request_pedestrian()
        elif r < .085:
            sim.state["fault_active"] = not sim.state["fault_active"]
    walk("random inputs, 20000 ticks", 20000, fuzz)

    # The monitor must be able to fail: three seeded defects.
    print("\nseeded defects (each must be reported)")
    ok = True
    good = {"north": "green", "south": "green", "east": "red", "west": "red",
            "pedestrian": "dont_walk"}
    for label, frames, want in (
        ("east green over north green", [good, dict(good, east="green")], "conflicting go"),
        ("green straight to red", [good, dict(good, north="red", south="red")],
         "green dropped with no yellow"),
        ("two ticks of yellow", [good] + [dict(good, north="yellow", south="yellow")] * 2
         + [dict(good, north="red", south="red")], "short yellow"),
    ):
        mon = Monitor(3, 4)
        for frame in frames:
            mon.sample(frame)
        hit = want in mon.faults
        ok &= hit
        print("    %-34s %s" % (label, "caught" if hit else "MISSED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
