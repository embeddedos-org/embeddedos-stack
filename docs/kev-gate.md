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

## The legacy-CPE class

The KEV gate needs a rule for **legacy CPEs**: devices that are
end-of-life, unpatchable, and still deployed. The canonical example:

- **D-Link DAP-1360 — CVE-2026-95675 (CVSS 9.8, unauthenticated root).**
  The device was retired in 2020; there is no patch and never will be.
  A KEV match on a legacy CPE cannot mean "patch it" — it must mean
  "isolate it": the gate's response for this class is a network-
  segmentation / retirement recommendation, not a version bump.

Rule: when a KEV catalog entry's CPE is EOL/retired, the gate reports
it under the legacy-CPE class with the isolation recommendation, so a
red gate on unpatchable hardware never blocks a build that cannot fix
it — it routes the finding to the network plan instead.

## Notes

- The reusable workflow (`embeddedos-org/.github`, `reusable-kev-scan.yml`)
  mirrors this script's conservative matching logic; both were fixed on
  2026-10-05 to use the live CSV feed (the JSON URL CISA retired now 404s).
- Billing-blocked per Aswin's 2026-10-06 policy: gate jobs queue and execute
  automatically once the org spending limit is raised; commits land
  CI-unverified meanwhile.
