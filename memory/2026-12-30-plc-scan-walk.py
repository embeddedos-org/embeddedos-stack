#!/usr/bin/env python3
"""A small PLC scan loop against the EoSim industrial simulator.

Signed: av_grogu - run 2026-12-30 domain (industrial automation)

Usage: python3 -B 2026-12-30-plc-scan-walk.py <EoSim checkout>

One scan = read inputs, evaluate one fixed rule, write outputs, kick the
watchdog. The rule here is a stand-in for EoS code; nothing of EoS runs.
It asks what a stop, a hung scan and a reset do. It prints findings and
exits 0 when the two seeded checks behave (the probe itself can fail).
"""
import random
import sys

sys.path.insert(0, sys.argv[1])
from eosim.engine.native.simulators.industrial import IndustrialSimulator  # noqa: E402


class VM:
    def __init__(self):
        self.peripherals = {}

    def add_peripheral(self, name, dev):
        self.peripherals[name] = dev


class Scan:
    """Belt runs while the stop is clear and the tank is below 80 C."""

    def __init__(self, sim, kick=True, latch=True):
        self.sim, self.p = sim, sim.vm.peripherals
        self.kick, self.latch, self.stopped = kick, latch, False

    def once(self, stop_input):
        if stop_input:
            self.stopped = True
        elif not self.latch:
            self.stopped = False
        run = not self.stopped and self.p["temp0"].temperature < 80
        self.p["motor0"].enabled = run
        self.p["motor0"].target_speed = 500 if run else 0
        self.p["relay0"].states[0] = run
        self.p["valve0"].positions[0] = 40.0 if run else 0.0
        if self.kick:
            self.p["wdt0"].kick()


def fresh():
    random.seed(1)
    sim = IndustrialSimulator(VM())
    sim.setup()
    return sim


def outputs(sim):
    p = sim.vm.peripherals
    return p["motor0"].enabled, p["motor0"].speed_rpm, p["relay0"].states[0], p["valve0"].positions[0]


def run(sim, scan, ticks, stop=False):
    for _ in range(ticks):
        scan.once(stop)
        sim.tick()


def main():
    ok = True
    sim = fresh()
    scan = Scan(sim)
    run(sim, scan, 100)
    print("1 running              ", outputs(sim))
    run(sim, scan, 1, stop=True)
    run(sim, scan, 99)
    held = outputs(sim)
    print("2 stop pressed, released", held)
    ok &= held[0] is False

    bad = fresh()
    s = Scan(bad, latch=False)
    run(bad, s, 100)
    run(bad, s, 1, stop=True)
    run(bad, s, 99)
    print("  seeded: no latch     ", outputs(bad), "-> caught" if outputs(bad)[0] else "-> MISSED")
    ok &= outputs(bad)[0] is True

    for armed in (False, True):
        sim = fresh()
        wdt = sim.vm.peripherals["wdt0"]
        wdt.enabled = armed
        run(sim, Scan(sim), 200)
        before = wdt.reset_count
        for _ in range(500):  # the scan hangs: nobody writes outputs or kicks
            sim.tick()
        print("3 scan hangs 500 ticks, watchdog %-8s" % ("armed" if armed else "as built"),
              "expiries", wdt.reset_count - before, "outputs", outputs(sim), "mode", sim.state["mode"])
        if armed:
            ok &= before == 0 and wdt.reset_count > 0

    sim = fresh()
    sim.load_scenario("emergency_stop")
    sim.tick()
    scan = Scan(sim)
    scan.once(False)
    print("4 outputs written between ticks while the simulator holds its stop:", outputs(sim))
    sim.tick()
    print("  after the next tick  ", outputs(sim))
    sim.reset()
    try:
        sim.tick()
        print("5 reset, then tick      works")
    except KeyError as exc:
        print("5 reset, then tick      KeyError", exc)
    print("probe checks", "OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
