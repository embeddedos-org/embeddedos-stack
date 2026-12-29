#!/usr/bin/env python3
"""One OSDP reader and one door controller, on an in-memory bus.

Signed: av_grogu - run 2026-12-28 domain (building automation, eAccess-Pro)

Needs: python3 -m venv v && v/bin/pip install libosdp==4.0.1
Run:   v/bin/python 2026-12-28-osdp-walk.py        exit 0 = every row as expected

Both ends are the same library (LibOSDP). The bus is a pair of byte queues,
so there is no RS-485 timing, no real reader and no EoS code in this.
The keys are made up for the test."""
import collections
import sys
import threading
import time

import osdp
from osdp import commands, events
from osdp.enums import CardFormat, LibFlag, LogLevel, OutputControlCode

ADDR = 5
KEY = bytes(range(16))
OTHER = bytes(range(16, 32))
GOOD = bytes.fromhex("01020340")
BAD = bytes.fromhex("0a0b0c40")
SECURE = LibFlag.EnforceSecure


class Bus:
    """Two one-way byte pipes plus a tap that records what a listener sees."""

    def __init__(self):
        self.pipes = (collections.deque(), collections.deque())
        self.tap = bytearray()
        self.cut = False
        self.lock = threading.Lock()

    def end(self, n):
        bus = self

        class End(osdp.Channel):
            def read(self, max_bytes):
                with bus.lock:
                    q = bus.pipes[n]
                    return bytes(q.popleft() for _ in range(min(max_bytes, len(q))))

            def write(self, buf):
                with bus.lock:
                    if not bus.cut:
                        bus.pipes[1 - n].extend(buf)
                        bus.tap.extend(buf)
                return len(buf)

            def flush(self):
                with bus.lock:
                    bus.pipes[n].clear()
        return End()


def card(data):
    return events.CardRead(format=CardFormat.Wiegand, data=data, bits=26)


def run(cp_key, pd_key, cp_flags=(), pd_flags=(), cut=False):
    bus, opened = Bus(), []
    caps = osdp.PDCapabilities([
        osdp.PDCapability(osdp.Capability.OutputControl, 1, 1),
        osdp.PDCapability(osdp.Capability.CommunicationSecurity, 1, 1),
        osdp.PDCapability(osdp.Capability.CardDataFormat, 1, 1),
    ])

    def on_command(cmd):
        if isinstance(cmd, commands.Output):
            opened.append(cmd)
        return None
    pd = osdp.PeripheralDevice(
        osdp.PDInfo(ADDR, bus.end(1), scbk=pd_key, flags=list(pd_flags)), caps,
        log_level=LogLevel.Critical, command_handler=on_command)
    cp = osdp.ControlPanel(
        [osdp.PDInfo(ADDR, bus.end(0), scbk=cp_key, flags=list(cp_flags))],
        log_level=LogLevel.Critical)
    pd.start(), cp.start()
    out = {"online": cp.online_wait(ADDR, 6)}
    out["sc"] = cp.sc_wait(ADDR, 2) if out["online"] else False
    for label, data in (("good", GOOD), ("bad", BAD)):
        before = len(opened)
        got = None
        if pd.submit_event(card(data)):
            got = cp.get_event(ADDR, 2)
        # The controller decides, not the reader.
        if isinstance(got, events.CardRead) and bytes(got.data) == GOOD:
            cp.submit_command(ADDR, commands.Output(
                output_no=0, control_code=OutputControlCode.TemporaryOn,
                timer_count=30))
            time.sleep(0.5)
        out[label + "_seen"] = isinstance(got, events.CardRead)
        out[label + "_unlock"] = len(opened) > before
    out["card_on_wire"] = GOOD in bytes(bus.tap)
    if cut:
        bus.cut = True
        t = time.time()
        gone = cp.offline_wait(ADDR, 15)
        out["cut_noticed_s"] = round(time.time() - t, 2) if gone else None
    cp.teardown(), pd.teardown()
    return out


OPEN = dict(online=True, good_unlock=True, bad_unlock=False)
CASES = [
    ("same key, both enforce", (KEY, KEY, [SECURE], [SECURE], True),
     dict(OPEN, sc=True, card_on_wire=False)),
    ("controller has no key", (None, KEY), dict(OPEN, sc=False, card_on_wire=True)),
    ("reader has no key", (KEY, None), dict(OPEN, sc=False, card_on_wire=True)),
    ("reader in install mode, no key", (KEY, None, [], [LibFlag.InstallMode]), {}),
    ("different keys, nobody enforces", (KEY, OTHER),
     dict(OPEN, sc=False, card_on_wire=True)),
    ("different keys, controller enforces", (KEY, OTHER, [SECURE]),
     dict(sc=False, good_unlock=False, card_on_wire=False)),
    ("no key at the reader, controller enforces", (KEY, None, [SECURE]),
     dict(sc=False, good_unlock=False, card_on_wire=False)),
    ("controller has no key, reader enforces", (None, KEY, [], [SECURE]),
     dict(sc=False, good_unlock=False, card_on_wire=False)),
]

if __name__ == "__main__":
    failed = 0
    for name, args, want in CASES:
        try:
            got = run(*args)
        except Exception as err:  # a refusal to start is a result too
            got = {"refused": "%s: %s" % (type(err).__name__, err)}
        wrong = {k: v for k, v in want.items() if got.get(k) != v}
        failed += bool(wrong)
        print("%-4s %-42s %s%s" % ("DIFF" if wrong else "ok", name, got,
                                   "  expected %s" % wrong if wrong else ""))
    sys.exit(1 if failed else 0)
