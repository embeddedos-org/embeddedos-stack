# Domain step — defence (roster index 2) · reference product eC4I-7000

Signed: av_grogu · run 2026-12-20 domain (17:17 PT slot) · cycle 2

File name: `briefs/2026-12-20-domain.md` already holds the main run's naval-maritime step, so this step is `briefs/2026-12-20-domain-defence.md` (same precedent as 2026-12-19).

Sources: the hardware repository's local clone at 794ae12 (fetched today), eos f1c210c, eBoot f318be1, eSec e226353, eNet c005e99, ebuild d30ae52, EoSim 9dbc079, www catalog (local clones, fetched today). One page-reading worker ran (AMD, NVIDIA, NSA pages); what it returned is marked "worker read" and was NOT opened by me.

## 0. The other loop's work, found first
Org search ("eC4I", "c4isr", "CNSA", "XCZU3EG", "10GbE"): the other loop SPECIFIED this domain. `eDefense_CAD_Design/c4isr/ec4i-7000-spec.md` (484 lines, commit fa5cf4d, PR #135, merged 2026-12-10, signed av_mando) decides the platform pin, the two-processor guard split, the JREAP-C and VMF feed contracts and the 8,000-track / 6-source targets, and lists 15 open items. I read the whole file. The register here now reads `specified` — his landing, recorded as read by me, not advanced by this slot. Nothing below redoes his decisions; it checks what the spec stands on. Already his and NOT repeated as findings: "Suite B" still in the datasheet and BOM, 14 layers against a 12-layer PCB line, `MAX32520-KIT` on a chip footprint, no power input connector, no update path, unnamed Zynq to Orin link, feed authentication open, licensed copies of the MIL-STDs as the precondition for any codec.

## 1. State of the art (short)
A command-and-control fusion node of this kind takes a tactical picture from external terminals over IP and serial, correlates tracks and shows one picture; classified and unclassified sides meet only through a one-way guard. Confidence: general knowledge plus the other loop's spec; nothing sourced by me this run.

## 2. Standards and regulatory movement (worker reads, 2026-12-20; quotes as returned)
- NSA, "The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ", printed "U/OO/194427-22 | PP-24-4014 | December 2024 Ver. 2.1" (nsa.gov copy): "CNSSP 15 states that by January 1, 2027, all new acquisitions for NSS will be required to be CNSA 2.0 compliant unless otherwise noted." Also: "By December 31, 2030, all equipment and services that cannot support CNSA 2.0 must be phased out unless otherwise noted"; "by December 31, 2031, CNSA 2.0 algorithms are mandated for use unless otherwise noted." That first date is twelve days away.
- Same document, algorithm table: AES "Use 256-bit keys for all classification levels"; "ML-KEM-1024"; "ML-DSA-87"; "Use SHA-384 or SHA-512"; LMS "All parameters approved ... LMS SHA-256/192 is recommended"; XMSS "All parameters approved". For signing: "NSA recommends using ... FIPS-validated LMS or XMSS hash-based signatures ... e.g., for firmware signing and software signing"; "Validated ML-DSA is approved for all signing use cases."
- Same document: "Any usage of Suite B or CNSA 1.0 algorithms will be required to transition to CNSA 2.0." Ed25519, EdDSA, Curve25519: NOT FOUND anywhere in its text.
- NOT read: a Ver. 2.2 of the FAQ (the other loop's spec cites one; the link failed today), the CNSA 2.0 algorithms advisory (link failed), CNSSP 15 itself. The version the quotes come from is 2.1; if 2.2 changed a date, these lines are stale.
- AMD, Zynq UltraScale+ MPSoC Product Selection Guide XMP104 (v2.8) and DS891 (v1.11.1, March 18, 2025): for ZU3EG the GTH and GTY cells are "-" (DS891 Table 4, SFVC784, ZU3EG: "0, 0"); "Four dedicated PS-GTR receivers and transmitters supports up to 6.0Gb/s data rates"; PS Ethernet is "Four 10/100/1000 tri-speed Ethernet MAC peripherals"; ordering: "E = Extended (Tj = 0°C to +100°C)", "I = Industrial (Tj = –40°C to +100°C)". The worker read the last mapping from a scrambled figure legend.
- NVIDIA Jetson Orin NX data sheet: both pages returned a footer only. Nothing is stated about the module's temperature range, Ethernet or power.
No claim of compliance, readiness or support follows from any of this. No KEV or CVE fact is stated (feed not read in this slot).

## 3. Checks on what the spec stands on (mine: files, arithmetic, script runs)
Agree with the spec: BOM extended costs sum to 1,830.12 (script); quantity 526 = 525 placed + the PCB, as the placement report says; power script prints 54.000 W, 1929 mA, 62.07 W; stack-up arithmetic gives 14 × 0.035 + 13 × 0.0854 = 1.60 mm.
New, not in the spec:
- **"10GbE x4" has nothing behind it.** The BOM has four SFP+ cages and eight gigabit PHYs; no 10G PHY, MAC or retimer line. Against the AMD worker read, U1 has four 6 Gb/s lanes and no faster ones; 10GBASE-R needs 10.3125 Gb/s. The spec's F1, F4, F10 and its feed table all land on J1-J4. Filed: hardware #157.
- **The ordered grade of U1 starts at 0 °C; the datasheet says −32 °C.** `XCZU3EG-1SFVC784E` against the AMD ordering text. Filed: hardware #158. The memory and eMMC part numbers carry no readable temperature suffix; held as a note in #158, not a finding.
- **The netlist is power distribution only** (fabrication notes say so: "No signal nets", "No pads", "No routing"). So "which memory hangs off which processor" (spec §8.11) cannot be answered from this repository at all; the spec's "confirm against the schematic" has no schematic to confirm against. Stated as an observation for the other loop, not filed.
- Lead, not a finding (pad size assumed, package pitch from memory): the stack-up's rules (0.70 mm via, 0.20 mm clearance) need 1.10 mm between pads; a 0.8 mm-pitch array has 1.13 mm on the diagonal before the pads are subtracted.

## 4. What the platform has for this product today (mine: greps and one script run)
- eos: no board file for a Zynq UltraScale+, an STM32U5 or a Jetson (93 entries under `boards/`; nearest are `generic-cortex-m33.yaml`, `generic-cortex-a55.yaml`). No file in eos, EoSim or eNet mentions SE050, MAX32520, MAX14830, DP83867, JREAP, Link-16 or VMF (grep count 0 each).
- Signing: every verifier in eos, eBoot and ebuild is Ed25519 (19, 34 and 13 files). ML-KEM, ML-DSA: 0 files in eos, eBoot, eSec, ebuild. LMS / XMSS: 0 in code; one eSec evaluation note mentions LMS as something mbedTLS has. SHA-384: 0 files. And the image header cannot carry one: `eboot/include/eos_image.h` asserts `EOS_SIG_MAX_SIZE == 64` (line 168) with `sig_type` fixed at offset 60, a contract eFirmware shares byte for byte. Any hash-based or ML-DSA signature is far larger than 64 bytes (sizes from memory, not read this run). So the platform cannot today sign or verify an image the way the NSA text asks for a new national-security acquisition, and adding it is an on-the-wire change in two repositories, not a new file.
- Key erase: no function in eos services, HAL or kernel that erases key material on a tamper event (greps for zeroise/zeroize, memzero, explicit_bzero, key erase: 0). The spec's safe state "zeroise on tamper" has no platform hook to call.
- EoSim `DefenseSimulator` (102 lines; runs by me with a stub VM): `radar_scan` threat level never falls (seed 1, 2000 ticks: only yellow and red seen, 1011 ticks contradict the target count) — filed EoSim #223 after three searches. `secure_boot` sets `encryption_active` at step 5 and verifies nothing; `comms_relay` changes nothing beyond the drift every scenario has (inside the G-ARCH-04 measurement); `reset()` then `tick()` raises KeyError (covered by #150, not re-filed). It has no tracks, no feeds, no guard: the other loop's D5 is the item for that.

## 5. Use case and pipeline stage
Unchanged and his: one common picture from JREAP-C and VMF feeds with a one-way guard, shown first in EoSim. Stage: `specified` (other loop, 2026-12-10). Nothing supported. Verified bundles 0.

## 6. Seams (mine)
1. A datasheet interface row with no part behind it (#157) · stage 1.
2. An ordered part that cannot start at the stated cold limit (#158) · stage 1, 6.
3. A signing format that cannot carry what the buyer's rule names, twelve days before the rule's first date · stage 6.
4. A simulator state that contradicts itself (#223) · stage 4, 5.

## 7. Growth proposals
Prefix G-DEF- grepped first across growth-backlog.md, STATE.json and briefs/: unused. The other loop's D1-D18 are his; none is renumbered or re-proposed here.
| ID | Name | Kind | Seam + stage | Layer | Home | Dependencies | Size | Seam | Ready | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| G-DEF-01 | Signature agility in the image format: a design note, then a header revision that can carry a signature larger than 64 bytes (length field or detached signature block), agreed in eBoot and eFirmware in one change set; first new verifier is verify-only LMS with the vectors of its specification; Ed25519 images keep booting | architecture | the image contract cannot carry any signature the NSA text names for firmware · 6, 7 | API | eBoot + eFirmware (+ ebuild signing step, eos services/crypto) | first-party read of SP 800-208 and the current CNSA 2.0 FAQ by whoever designs it; eFirmware rule 1 (contract lands in both); the other loop's D1/D9/D13 (hardware-side refresh, his); Contract-change: yes | S (note) / L (format + verifier) | 4 | 2 | §2, §4 |
| G-DEF-02 | eC4I-7000 parts that can do what the datasheet says: 10G lanes (#157), temperature grade (#158), a temperature-grade column in the BOM | hardware + docs | catalog claims with no part behind them · 1 | neither | hardware repository | the other loop's D1 (his); a first-hand read of the AMD ordering figure | S | 4 | 3 | §3; hardware #157, #158 |
| G-DEF-03 | EoSim defence simulator states what it means: threat level follows the count or is named a latch (#223); `secure_boot` and `comms_relay` either do something or go | feature | a state that contradicts itself · 4, 5 | API (+MCP via EoSim) | EoSim | none; stays clear of the other loop's D5 (fusion-node simulation) | S | 3 | 5 | §4; EoSim #223 |

## 8. New fact for an item already with Aswin (not a new question)
The hardware repository answered today under the name this session holds: reads worked, and issues #157 and #158 were created through `embeddedos-org/ecad-hardware-products` (the new name is refused, the old one redirects). The nine notes earlier runs could not file there (eSM-3P, eDCDC-5kW, eVent-Pro, eWarehouse-1T, eTCU-Pro, eBMS-100A, eVCU-Pro, eRadar360, eNav-ECDIS) are fileable again; they are queued for the main run, not filed in this slot.

Pointer 2 -> 1 (space-satellite, eCUBE-3U-OBC).
