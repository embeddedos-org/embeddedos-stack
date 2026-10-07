# KEV gate — unified build

The unified-build workflow gates on the CISA Known Exploited Vulnerabilities
(KEV) catalog: every build scans its SBOM (`scripts/kev_scan.py`, stdlib-only,
live CSV feed) and fails the gate on a KEV match. This is the org's EU CRA
readiness posture — known-exploited components never ship silently.

## Monthly device-CVE feed subscription (2026-10-07)

The KEV CSV is the machine-readable source of truth. Its human-readable layer
is the monthly **"Open-Source Device CVEs: What to Patch by Vertical"** series
(dev.to, by raghu_bharadwaj) — monthly cadence, per-vertical tables
(automotive / industrial / medical / consumer), covering Mbed TLS, U-Boot,
Trusted Firmware-A, SQLite, BlueZ, GRUB2.

The unified build subscribes to this series as standing input to the KEV/CRA
workflow:

- Each month's edition is triaged against the org's SBOM inventory; anything
  in our verticals that the KEV scan has not already flagged gets a tracking
  issue in the owning repo.
- September 2026 datapoint: U-Boot 2026.07 no longer clears the month —
  network-boot fixes landed in 2026.10-rc3..rc5 (eBoot's audit baseline must
  re-baseline on 2026.10); SQLite checked clean for September.

## Notes

- The reusable workflow (`embeddedos-org/.github`, `reusable-kev-scan.yml`)
  mirrors this script's conservative matching logic; both were fixed on
  2026-10-05 to use the live CSV feed (the JSON URL CISA retired now 404s).
- Billing-blocked per Aswin's 2026-10-06 policy: gate jobs queue and execute
  automatically once the org spending limit is raised; commits land
  CI-unverified meanwhile.
