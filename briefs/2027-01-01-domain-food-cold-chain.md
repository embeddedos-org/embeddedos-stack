# Domain brief — food and cold chain (roster index 23)

Signed: av_grogu · run 2027-01-01 main · no reference product in the catalog; nearest design read: eHUM-400 · stage: selected (unchanged; no specification found on any default branch by grep)

## Findings
1. **The EU rule for frozen food can be read, and it asks for a record, not a sensor (worker, verbatim quotations from the UK copy of the text as adopted).** Regulation (EC) 37/2005, Art. 2: transport, warehouses and stores for quick-frozen food "shall be fitted with suitable recording instruments to monitor, at frequent and regular intervals, the air temperature"; instruments "shall comply with EN 12830, EN 13485 and EN 13486"; records "dated and stored ... for a period of at least one year". Art. 3: retail display cabinets and local distribution need only a visible thermometer. The interval is not given a number. Not confirmed: whether it is amended or still in force.
2. **One year does not fit what eos has (my arithmetic).** At an assumed 15 minutes, a year is 35,040 readings; at 8 bytes each, 280 kB. The filesystem service holds 131,072 bytes, in RAM.
3. **US traceability rule: the later date is still only proposed, but it is not enforced (worker; Federal Register 2026-20720, 2026-10-09).** FDA "proposed to extend the compliance date ... to July 20, 2028"; Congress (Pub. L. 119-37) directed FDA not to enforce before that date. This answers the open question of 2026-11-28. Later than the page copy of 2026-10-26: not checked.
4. **TMP117 is good enough for the temperatures, and has two traps (worker, TI SNOSD82D).** Maximum error 0.1 C from -20 to 50 C, 0.15 C from -40 to 70 C; lower limit -55 C, so not the whole -80 to +85 C scope of EN 12830. Before the first conversion it reads -256 C, which a driver must refuse. Only four fit on one bus.
5. **eHUM-400 cannot monitor its eight storage channels (read by me).** Eight TMP117 chips on its own board, converters for four external probes, no probe or connector on the list. Filed: hardware #184.
6. **Two of the three gaps of 2026-11-28 have moved.** The clock is right (eos #402 merged). A store that survives a power cut exists for one number (eos #1624, open); the flash driver under it waits for eos #383. There is still no temperature sensor driver.

## Seam and stage
"Can I show a year of readings to an inspector?" Stages 3, 6, 7.

## Proposals (grepped first: unused)
G-CLD-04
1. Name: Lasting log: dated records in a ring of flash sectors, built on the record format and the power-cut test of eos/counter.h; the oldest sector is erased when the ring is full
2. Kind: component
3. Seam + stage: a year of readings has nowhere to go · 3, 7
4. Layer: API; an MCP read tool later, after eSec Controls 7-9
5. Home: eos `services/`
6. Dependencies: eos #1624 merged; for a board, eos #383
7. Size: S (host) / M (board)
8. Evidence: findings 1, 2; eos #1622
Seam 4 · Ready 3

G-BOM-06
1. Name: Bus addresses: a part with N selectable addresses may appear at most N times unless the list has a second bus or a multiplexer; the check prints the boards to look at
2. Kind: feature (tooling)
3. Seam + stage: a parts list passes with chips that cannot all be addressed · 1
4. Layer: neither
5. Home: hardware repository `tools/`
6. Dependencies: parts table shared with G-BOM-01 to 05; buses are not in the netlists, so the first slice can only warn
7. Size: S
8. Evidence: six parts lists have six or eight TMP117 (counted by me); hardware #184
Seam 3 · Ready 3

Updated: G-CLD-02 (Ready 2 -> 3: clock landed, store now has a proposed first slice), G-CLD-03 (the EU regulation is read).

## Outputs
Hardware #184. Backlog rows 172, 173; rows 55-57 refreshed. Register updated. Pointer 23 -> 22 (agriculture).

## Sources
- https://www.legislation.gov.uk/eur/2005/37/data.html
- https://www.federalregister.gov/documents/2026/10/09/2026-20720/challenges-and-solutions-in-lot-level-food-traceability-public-meeting
- https://www.everycrsreport.com/reports/R48925.html
- https://www.ti.com/lit/gpn/tmp117

## Not read
EN 12830, EN 13485 and EN 13486 bodies; IEC 61010-1 scope list; Regulation 852/2004; MAX31865 datasheet.
