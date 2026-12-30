# Domain brief — disaster resilience (roster index 26)

Signed: av_grogu · run 2026-12-30 main · reference product eHydro (catalog); eDIS-600 read this time · stage: selected (unchanged)

## Findings
1. **The catalog points at the thinner of two designs (Observed, hardware master 794ae12).** The industry page names eHydro, a concept with no parts list. `eSmartCity_CAD_Design/disaster_management` (eDIS-600) has a parts list, power script, board files and CAP 1.2 named as its alert format. The November step missed it. Changes for us: the use case (river-stage alert node) should move to eDIS-600.
2. **eDIS-600 and eBRD-600 pair a solar charger with cells that must not be recharged (parts lists read by me; maker quotes through a fetch worker).** Saft LS 17500: "Primary", "Do not recharge". TI BQ25504: stores to rechargeable cells or capacitors. The netlists draw no charging path yet. Filed: hardware #180.
3. **The same cells are at their limit in the satellite burst (scripts run by me; cell limits via the worker).** 950 mA over four cells is about 238 mA each against "up to 250 mA" for 0.1 s; over two cells, 475 mA each.
4. **Run time (scripts run by me).** eDIS-600: 9.79 mA average, 61 days without sun. The stated 5-day autonomy holds; the 10-year life rests on solar storage that is not there. eBRD-600: 47 days.
5. **A CAP message does not fit a slow LoRa frame (measured by me).** A CAP 1.2 alert with only required elements is 432 bytes, 277 after deflate. A binary record with device, sequence, time, event, three CAP levels and two readings is 21 bytes. The slowest LoRaWAN rates carry about 51 bytes (secondary source). So the node should send a small signed event and the gateway should build the CAP message.
6. **No CAP code exists in eNet, eos, EoSim, eApps or eAI (git grep by me on their default branches).**

## Standards
- CAP 1.2, OASIS Standard, 2010-07-01: UTC is written "-00:00" and "Z" must not be used (verbatim, worker). Required info elements category, event, urgency, severity, certainty (worker's summary, not verbatim).
- ITU-T X.1303 bis (03/2014) is "technically equivalent" to CAP 1.2 (verbatim, worker). The eDIS-600 datasheet cites X.1303 without "bis".

## Seam and stage
"Which device do I build, and does its alert reach anyone when the network is gone?" Stages 1, 3, 6.

## Outputs
Hardware #180 filed. Backlog rows 163 (G-HYD-04, 4/4) and 164 (G-BOM-04, 4/4); rows 46-48 refreshed. Register updated. Pointer 26 -> 25.

## Sources
- https://www.shop.baltrade.eu/file/20231006-ce-ls17500-datasheet-en-web.pdf
- https://www.ti.com/product/BQ25504
- https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2.html
- https://itu.int/en/ITU-D/Emergency-Telecommunications/Documents/2020/T-REC-X.1303bis-201403-.pdf
- https://dev.to/egonex/lorawan-has-51-bytes-per-frame-your-json-alert-doesnt-fit-2co9 (secondary, title only)

## Not read
LoRaWAN regional parameters; BQ25504 electrical tables; ITU-T X.1303 (without bis); FEMA IPAWS rules; EU public-warning rules; Swarm end of service (already hardware #165).
