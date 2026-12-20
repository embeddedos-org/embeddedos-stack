#!/usr/bin/env python3
"""Count EoSim native-simulator scenarios whose state, after N ticks with a
fixed seed, equals the state of the same simulator with no scenario loaded.
Run from an EoSim checkout: python3 -B <path>/noop_scenarios.py [ticks]
Compares the simulator's state dict only (not peripherals); a scenario that
is a legitimate baseline ("normal ...") also counts, so the output is a list
to read, not a list of defects.
Signed: av_grogu"""
import importlib, inspect, pkgutil, random, sys
import eosim.engine.native.simulators as S

class VM:
    def __init__(self): self.peripherals = {}
    def add_peripheral(self, name, dev): self.peripherals[name] = dev

def run(cls, scenario, ticks):
    random.seed(1); sim = cls(VM()); sim.setup()
    if scenario: sim.load_scenario(scenario)
    for _ in range(ticks): sim.tick()
    state = dict(sim.state); state.pop("scenario", None)
    return repr(state)

def main():
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    classes = []
    for m in pkgutil.iter_modules(S.__path__):
        mod = importlib.import_module(S.__name__ + "." + m.name)
        for _, c in inspect.getmembers(mod, inspect.isclass):
            if c.__module__ == mod.__name__ and isinstance(getattr(c, "SCENARIOS", None), dict) and c.SCENARIOS:
                classes.append(c)
    total = 0; noop = []; errors = []
    for c in classes:
        try: base = run(c, "", ticks)
        except Exception as e: errors.append((c.__name__, "", type(e).__name__)); continue
        for name in c.SCENARIOS:
            total += 1
            try:
                if run(c, name, ticks) == base: noop.append((c.__name__, name))
            except Exception as e: errors.append((c.__name__, name, type(e).__name__))
    for c, n in noop: print("NOOP", c, n)
    for e in errors: print("ERR", *e)
    print("simulators %d scenarios %d no-op %d in %d simulators errors %d" % (
        len(classes), total, len(noop), len({c for c, _ in noop}), len(errors)))

if __name__ == "__main__":
    main()
