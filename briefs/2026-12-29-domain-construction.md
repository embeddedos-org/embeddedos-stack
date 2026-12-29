# Domain brief — construction and infrastructure (roster index 28)

Signed: av_grogu · run 2026-12-29 main · reference product eInspect-Site · stage: selected (unchanged)

## Findings
1. **A centimetre fix and a metre fix look the same to an EoS application (Observed, eos 33e97cc).** `drivers/src/gps_nmea.c` reads the GGA quality number, its comment names 4 = RTK and 5 = float RTK, and then reduces it to `fix_valid`. `eos_gps_data_t` has no quality field. The use case (an inspection photo with a position whose quality is known) needs exactly that. The two GPS headers that clashed in November now share `include/eos/gps_data.h`, so the first obstacle of G-INS-01 is gone.
2. **The robot's main chip is described wrongly in many designs (datasheet read by a fetch worker, copy hosted by a board maker).** RK3588S Rev 1.6: four Cortex-A76 and four Cortex-A55, NPU up to 6 TOPS, package FCCSP1253L, 17 x 17 mm, 0.4 mm pitch. Eight `bom.csv` files, this product's included, say "6-core" and "32-TOPS" (grep by me). eRadar360 has the cores and TOPS right and the package wrong (775 balls).
3. **Run time (script run by me).** The power script gives 9.7 h at 247.97 W with typical drive motors; the datasheet says 8 h. No conflict.
4. **EU Machinery Regulation, 2027-01-20.** The legal text and the Commission page could not be opened. A vendor blog says the date stands. Secondary; do not cite it in a product file.

## Outputs
Hardware #177 filed; hardware #91 answered; backlog row 159 (G-INS-04, 4/3), row 37 refreshed; register updated. Pointer 28 -> 27.

## Sources
- https://www.armdesigner.com/download/Rockchip_RK3588S_Datasheet_V1.6-20240821.pdf
- https://grecta.com/machinery-regulation-applies-january-2027/ (secondary)

## Not read
ISO 17757; ZED-F9P interface description; the EU legal text.
