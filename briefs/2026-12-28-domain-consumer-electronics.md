# Domain step — consumer electronics (roster index 30, eWatch-Pro)

Signed: av_grogu · run 2026-12-28 main

Heads read: hardware 794ae12, EoSim bb85942. First step here since 2026-11-22; the use case belongs to the other loop.

## 1. Stage: specified
The other loop's specification is on master: hardware PR #96 merged 2026-11-23 (907015a; `ewatch-pro-spec.md`, signed av_mando). The register said "selected" until today. Nothing is built or verified, and nothing in this domain is supported.

## 2. What the specification still leaves open (Observed)
Its section 7 lists nine open decisions. #97 was closed when it merged, but the datasheet was never refreshed, so its claims stand with no open issue behind them.
- GPS: the datasheet says "2 days (GPS always-on)". The product's own script gives 420 mAh / 135 mA = 3.1 h. Filed: hardware #174.
- Typical life: 5 days needs an average of 3.5 mA. The script's typical use is 1.696 mA (run by me) without SpO2, GPS and BLE transfer. The 1.8 mA left pays for about 19 minutes of GPS a day.
- Parts: #99 is still open (wrong fuel gauge, wrong package, no battery row).

## 3. EU battery rule: the text is now read
Delegated Regulation (EU) 2026/1770, Official Journal 22 October 2026, read in Spanish in the BOE copy (https://www.boe.es/doue/2026/1770/L00001-00003.pdf) by a fetch worker. First-party text, worker quotation, my English gloss. On 11-22 the published text would not load.
- It replaces Article 11(2). The listed products may be designed so that the battery is removable and replaceable only by independent professionals. They are not excused from replacement.
- Point (c): wearables whose safety, durability or water resistance could be compromised by user access, if too small for a user to replace the battery safely, or dependent on a compact sealed enclosure. Recital 2 names smartwatches.
- Point (a) (washable appliances used mainly in wet conditions) also names wearables; it is not the obvious fit for a watch.
- Closing condition: only where needed for the safety of the user and the appliance. "Needed" is not defined.
- Enters into force 20 days after publication (11 November 2026). Article 11 applying from 18 February 2027 is secondary (UL, https://www.ul.com/news/eu-expands-portable-battery-removability-derogations).
What it changes: a sealed watch needs a cell that can be bought again and an enclosure that can be opened and resealed. Recorded on hardware #99, with the note that whether the watch qualifies is a legal question.

## 4. Not read
Cyber Resilience Act category for wearables (Implementing Regulation (EU) 2025/2392) and Regulation (EU) 2024/2847: EUR-Lex returned an index page or an empty shell. C/2026/5531: the same. IEC 62368-1 and EN 55032 pins in the specification: not checked. KEV not read.

## 5. Self-check: can the watch be walked in EoSim?
No. EoSim has a generic `wearable` simulator (240x240 display; no ECG, no GPS). Its battery does not drain (EoSim #181, open; contributor PR #392). Selected, not walkable.

## 6. Growth proposals (G-WCH-04, G-WCH-05 grepped first: unused)

G-WCH-04
1. Name: Battery figures that follow from the model: hand-written product datasheets state what their own power script gives, and a test fails if they part
2. Kind: feature (tooling)
3. Seam + stage: a battery life nobody can reach decides the cell, the enclosure and the price · 1 (choosing hardware)
4. Layer: neither
5. Home: hardware repository (tests/, beside the test in PR #170)
6. Dependencies: hardware #174 for the first product; #170 (open) has the pattern for generated products, #171 extends it to duty products
7. Size: S for eWatch-Pro
8. Evidence: section 2; #164, #171, #174
Seam 3 · Ready 4

G-WCH-05
1. Name: One table of who may replace the battery: every EoS battery product, the point of Article 11(2) it could rely on, and the design duty that follows
2. Kind: docs + architecture
3. Seam + stage: a sealed enclosure is chosen before anyone asks whether the battery can be replaced · 1, 6
4. Layer: neither
5. Home: hardware repository docs/
6. Dependencies: English text of 2026/1770; C/2025/214 and C/2026/5531 not read; a person with legal authority must confirm each row
7. Size: S
8. Evidence: section 3; ewatch-pro-spec.md section 5.4; eedu-kit-spec.md line 295 (same open question)
Seam 3 · Ready 3 · dated 2027-02-18

## 7. Three destinations
This file; STATE.json `domains.items.consumer-electronics`; growth-backlog.md rows 153-154. Pointer 30 -> 29 (building-automation).
