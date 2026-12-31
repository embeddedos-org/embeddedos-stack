# Domain brief — environment and climate (roster index 25)

Signed: av_grogu · run 2026-12-31 main · reference product eEnvStation; first parts list read: eCS-200 · stage: selected -> specified

## Findings
1. **A specification exists (Observed, hardware master df63d48).** `eSmartCity_CAD_Design/urban_infrastructure/eenvstation-spec.md`, signed av_mando, merged as #129 on 2026-12-05. It takes eCS-200 as the starting point for the sensors. Stage set to "specified" on that.
2. **eCS-200 cannot power its own particulate sensor.** SPS30: 4.5 to 5.5 V (datasheet 2.0, worker). The only regulators are TPS62840, step-down, 3.6 V at most (TI page, worker); the cells give about 4.2 V. Filed: hardware #181.
3. **Its power budget cannot give valid hourly means.** Sensors on 18 % of the time = 10.8 minutes an hour; Directive (EU) 2024/2881 Annex V section C asks for 75 % (45 minutes). At 75 %: 115 mA and 5.1 days instead of 32.5 mA and 18.0 days (script run by me; second figure computed by me). Filed: hardware #182.
4. **The SPS30 can support a PM2.5 figure, hardly a PM10 one.** At the 2030 daily limits: PM2.5 at 25 ug/m3, device-to-device spread 5 + 5 % = 6.25, allowance for indicative daily means 35 % or 8.8 (higher counts) = 8.8. PM10 at 45: spread 25, allowance 50 % or 22.5 = 22.5. So the maker's spread alone uses more than the PM10 allowance. The maker also says PM4 and PM10 are "calculated based on distribution profile of all measured particles". Caution: maker's precision and the directive's uncertainty are not the same quantity; this is a screen, not a test under CEN/TS 17660-2.
5. **Everything a host test for a driver needs is on the datasheet page:** address 0x69, 100 kbit/s, commands 0x0010 / 0x0104 / 0x0202 / 0x0300, CRC-8 polynomial 0x31 start 0xFF, worked example CRC(0xBEEF) = 0x92 (checked by me with a short script), 60-byte float or 30-byte integer reply. This unblocks the host half of G-ENV-01.
6. **67 generated netlists put every chip on one supply net, `VDD` (counted by me).** The generator has no supply voltage per part, so no check can see finding 2 in another design.

## Regulation (worker, EUR-Lex PDF; not read by me)
- Transposition "by 11 December 2026" (Art. 30(1)); 2004/107/EC and 2008/50/EC "repealed with effect from 12 December 2026" (Art. 31(1)). Both dates have passed.
- Limits from 2030: PM2.5 10 ug/m3 a year, 25 a day; PM10 20 a year, 45 a day (18 days a year may exceed).
- Coverage for indicative measurements: 13 % for annual means, 50 % for 1-hour to 24-hour means. 24-hour mean: at least 18 hourly values.
- "Sensor systems" appear in recital 17 only, in the part read; the text after Annex VI was not read.

## Seam and stage
"Will the numbers from my node count?" Stages 1, 3, 6.

## Outputs
Hardware #181, #182. Backlog rows 168 (G-ENV-04, 4/4) and 169 (G-BOM-05, 4/4); rows 49, 50 refreshed. Register updated. Pointer 25 -> 24.

## Sources
- https://sensirion.com/media/documents/8600FF88/64A3B8D6/Sensirion_PM_Sensors_Datasheet_SPS30.pdf
- https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ%3AL_202402881
- https://www.ti.com/product/TPS62840

## Not read
STM32U575 and SFA30 datasheets, SCD41, CEN/TS 17660 classes, national transposition, IEC 61010-1.
