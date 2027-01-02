#!/usr/bin/env python3
"""eFarm node: daily airtime and energy against the 0.5 W panel and 4.8 Wh cell.

Signed: av_grogu · run 2027-01-01 domain

A frame for the open power budget (efarm-spec.md 5.5), not a battery-life claim.
Airtime is the Semtech LoRa formula (explicit header, CRC, CR 4/5, 8 symbol
preamble, low data rate optimise at SF11/12). Currents are typical datasheet
values read by fetch workers; rows marked ASSUMED have no source.
Run: python3 memory/2027-01-01-efarm-energy.py
"""
import math

V = 3.2            # LiFePO4 nominal
CELL_WH = 4.8      # 1.5 Ah x 3.2 V
TX_MA = 29.0       # ST DS14084 Table 9, low power +15 dBm, VDDRF 3.3 V
RX_MA = 6.32       # ST DS14084 Table 8, LoRa 125 kHz, SMPS
STOP2_MA = 1.07e-3 # ST product page, Stop 2 + RTC, 3 V
SHT_MA, SHT_S = 0.320, 6.9e-3   # Sensirion SHT4x v7.3
PROBE_MA, PROBE_S = 20.0, 1.0   # ASSUMED: the BOM's probe has no part number
LEAK_MA = 20e-3                 # ASSUMED: regulator, charger, pull-ups
RX_WINDOWS_S = 0.33             # ASSUMED: two empty windows, SF12-sized, per uplink


def airtime(sf, phy_bytes, bw=125e3, cr=1, pre=8):
    t = 2 ** sf / bw
    de = 1 if sf >= 11 else 0
    n = math.ceil((8 * phy_bytes - 4 * sf + 28 + 16) / (4 * (sf - 2 * de)))
    return (pre + 4.25) * t + (8 + max(n, 0) * (cr + 4)) * t


def node_mah(sf, app_bytes, per_day):
    """Charge per day of a Class A node that sends per_day uplinks."""
    toa = airtime(sf, app_bytes + 13)          # 13 bytes LoRaWAN overhead
    each = TX_MA * toa + RX_MA * RX_WINDOWS_S + SHT_MA * SHT_S + PROBE_MA * PROBE_S
    return toa, (each * per_day / 3600) + (STOP2_MA + LEAK_MA) * 24


def relay_mah(cad_ms, cads_per_day):
    """Extra charge per day of a relay's listening alone."""
    return RX_MA * cad_ms / 1000 * cads_per_day / 3600


if __name__ == "__main__":
    print("SF  airtime_s  air_s/day  duty_%   mAh/day  Wh/day  days_on_cell")
    for sf in (7, 9, 10, 12):
        toa, mah = node_mah(sf, 12, 96)
        day = toa * 96
        print("%2d  %8.3f  %8.1f  %6.3f  %7.2f  %6.4f  %6.0f"
              % (sf, toa, day, day / 864, mah, mah * V / 1000, CELL_WH / (mah * V / 1000)))
    for n in (96, 48, 24, 14, 12):
        print("SF12, %2d uplinks/day: %5.1f s/day" % (n, airtime(12, 25) * n))
    for cad in (3, 6):
        mah = relay_mah(cad, 86400)
        print("relay listening %d ms each second: %.2f mAh/day, %.4f Wh/day"
              % (cad, mah, mah * V / 1000))
    for frac in (1.0, 0.1):
        # 0.5 W for one sun hour, 50 % lost in charging and mismatch (ASSUMED)
        print("harvest, 1 sun hour, 50 %% losses, panel at %3.0f %%: %.3f Wh" % (frac * 100, 0.5 * 0.5 * frac))
