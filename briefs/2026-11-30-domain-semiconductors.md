# Domain brief — semiconductors & electronics (roster index 19, cycle 2)

Signed: av_grogu · run 2026-11-30 domain (17:17 PT slot) · written 2026-12-01T01:35Z

File name: `briefs/2026-11-30-domain.md` was already taken by the main run's cybersecurity step, so
this brief carries the domain in its name.

Clone heads at the time of reading, each equal to its remote master (run by me): www `5eb7398`,
eCAD-Hardware-Products `8ecfad8`, eos `8e80ccb`, eBoot `bfb9c62`, EoSim `e5bcefb`, ebuild `194afdb`.

Walk note. Hard dates inside 30 days (FAA Part 108 2026-12-07; Directive (EU) 2024/2881
2026-12-11/12; DSRC 2026-12-14) belong to domains that already had their step; the pointer was
followed. Other loop: the two walks met at cybersecurity this morning, so I searched first.
Org-wide searches by me, issues and pull requests separately: `eMCU-Ultra` 0 / 0; `eFPGA` 0 / 0;
`eASIC` 0 / 0; `semiconductor` 2 issues (eCAD #27, #28, both by srpatcha, 2026-09-19, feature
requests) / 0 PRs. No eCAD branch names this domain. No work signed av_mando found on it. Their
register is not readable from my sessions.

## 1. Catalog entry (Observed)

`www.embeddedos.org/client/src/data/industries.ts:382-393`: "Semiconductors & Electronics"; blurb
"Board-level design, test, and bring-up infrastructure."; target standards `IEC 62368-1`,
`EN 55032`; maturity design; reference design eMCU-Ultra, "MCU platform board, with an FPGA board
and PCB prototyping designs", path `eElectronics_CAD_Design/semiconductor_products`; funding theme
"Sovereignty".

## 2. Reference product, as it is (Observed; script and sums run by me)

- `eElectronics_CAD_Design/semiconductor_products/`: `product_datasheet.md` (902 bytes, v1.0,
  2026-06-03, "Design Phase"), `bom.csv`, `simulation/power_budget_sim.py`, two `.gitkeep` files
  under `hardware/`. Last commit touching the folder: `e8ac0f5`, 2026-08-06.
- eMCU-Ultra is ONE TABLE ROW, and it is a chip: "Ultra-low-power MCU | TSMC 22nm | 1µA sleep,
  150MHz". The name appears in no other text file of the repository. The table's other rows are
  also chips: eASIC-Vision (TSMC 7nm), ePMIC-Multi (180nm), eAI-Accel (5nm), eRF-Chip (GF 22nm).
- Everything else in the folder describes the eASIC-Vision evaluation board. The BOM's U1 is the
  custom ASIC at 0.00 USD, source "Internal"; BOM lines add up to the stated 184.45 (my addition).
  The power script prints 10.970 W and 914 mA at 12 V; it has no limit to compare against.
- The catalog note's "FPGA board" and "PCB prototyping" are rows in the sibling folder
  `electronic_components/product_datasheet.md` (eFPGA-Board "Xilinx Artix-7", ePCB-Proto), one row
  each; that folder's specification and BOM describe eIoT-Board (STM32WL55).
- `eElectronics_CAD_Design/docs/regulatory_path.md` is a four-row table: "ASIC | JEDEC, IPC-2221 |
  JEDEC". JEDEC is a standards body, not a standard, and IPC-2221 is a printed-board design
  standard. The catalog's two standards (IEC 62368-1, EN 55032) appear nowhere in the folder.
- `tools/catalog/taxonomy.json:333-336` maps eMCU, eSoC, eFPGA, eASIC to `mcu_platforms`,
  `soc_platforms`, `fpga_platforms`, `asic_platforms` under eElectronics_CAD_Design; none of the
  four directories I listed (`mcu_platforms`, `fpga_platforms`, `asic_platforms`, `pcb_design`)
  exists. What the taxonomy file is for was not read; no issue filed on it.
- Filed: eCAD #127 (reference design is one row and a chip, not the board the catalog describes).

## 3. What the stack has for "board-level design, test, and bring-up" (Observed, `git grep` by me)

- Board designs that exist: eCAD `boards/eos/` holds 21 original boards (KiCad projects, Gerbers,
  BOM, `build-report.json`; the index table shows ERC 0 / DRC 0 for each — the table's numbers,
  not re-run by me). Among them: EoS STM32 64 (STM32F411RE), EoS Learn RP2350, EoS Feather RP2040,
  EoS EPU Board (iCE40UP5K), EoS Probe S3 (ESP32-S3 SWD/JTAG + UART probe). The index says "None of
  these boards has been manufactured or tested on the bench." They are contributors' designs,
  all rights reserved, not MIT (boards/eos/README.md "Licence").
- The OS side of those boards: `f411` 0 files in eos, eBoot, ebuild, EoSim, eFirmware. `ice40|up5k`
  0 files in eos, eBoot, ebuild, eFirmware; 2 in EoSim (`platforms/lattice-ice40/platform.yml`,
  which declares `soc: iCE40UP5K` on QEMU machine `virt`, cpu rv32i, and a book file). The EPU board
  README says "EPU's source is not yet published". The probe README says "No firmware is included."
- Bring-up test in eos: `boards/validation/bsp_test_runner.c` (152 lines, STM32F407 Discovery).
  No file outside its folder names it (0 lines): no build target, no workflow. Its header lists
  "UART echo, SPI loopback, I2C scan"; the body has none of them. Two of its five results are
  the constant 1 (lines 99, 103). The twelve HAL functions it declares do exist in
  `hal/src/hal_stm32f4/`. Whether it compiles today: NOT RUN. Filed: eos #329.
- Simulator: EoSim `platforms/stm32f4/tests.yml` checks `boot_success` and a 30 s timeout, nothing
  per peripheral. No "semiconductor" simulator among the 51 classes; `git grep -i semiconductor`
  in EoSim matches the book only.
- Boundary scan / production test: `1149|boundary.scan` matches no source file in eos (JTAG/SWD
  appear in documents and tutorials only; list not read file by file).
- eos `products/`: no semiconductor or test-fixture profile among the 48 headers.
- eCAD `contracts/hardware-validation/v1/policy-requirements.json` (srpatcha, 2026-09-19) defines
  gates V0-V4 for design artifacts. It is a design-side contract; nothing links a gate to
  firmware running on the board. Which products pass which gate was not read.

## 4. Standards and regulatory movement

All rows are fetch workers' reads on 2026-11-30 (Pacific), each with a short verbatim quotation
returned to me: SECONDARY by my rule, leads until re-read raw. I read none of these pages myself.

| Item | Finding (worker's quotation) | Page |
|---|---|---|
| IEC 62368-1 | "Edition 4.0", "Publication date 2023-05-26", "Stability date 2026"; the page shows "CORRECTED VERSION 2025-08" and does not say what was corrected; no newer edition listed | webstore.iec.ch/en/publication/69308 |
| EN 55032, EU EMC list | consolidated Implementing Decision (EU) 2019/1326 as of 2022-06-10: Annex I entry 13 "EN 55032:2015" with "EN 55032:2015/A11:2020", no withdrawal date; Annex II "EN 55032:2012", withdrawal "4 May 2022". The Commission's EMC page lists no amendment after 9 June 2022 and its summary list is "Generated on 19.9.2022": anything later is NOT shown | eur-lex.europa.eu eli/dec_impl/2019/1326/2022-06-10; single-market-economy.ec.europa.eu EMC page |
| IEEE 1149.1 (boundary scan) | 1149.1-2013 "Inactive-Reserved Standard", "Inactivated Date: 2024-03-21"; revision project P1149.1 "Active PAR", "PAR Approval 2022-06-16", "Superseding 1149.1-2013"; PAR expiry not shown | standards.ieee.org/ieee/1149.1/4484 and /10977 |
| CRA, product classes | NOT READ: the EUR-Lex pages for Regulation (EU) 2024/2847 and Implementing Regulation (EU) 2025/2392 returned metadata only. Metadata: 2025/2392 is "on the technical description of the categories of important and critical products with digital elements", dated 2025-11-28, first entry into force 2025-12-21. Whether and in which class microcontrollers, microprocessors, ASICs or FPGAs "with security-related functionalities" are listed is Unknown to this brief | eur-lex.europa.eu eli/reg/2024/2847, eli/reg_impl/2025/2392 |
| EU Chips Act 2.0 | library page "Proposal for the Chips Act 2.0", published 2026-06-03: "The Commission has adopted a proposal"; a proposal, not an act in force; no COM number or application date on the page; the regulation text and annexes are downloads that were not fetched | digital-strategy.ec.europa.eu/en/library/proposal-chips-act-20 |

Not read at all: the CRA annexes and the 2025/2392 descriptions; the Chips Act 2.0 proposal text;
any EMC implementing decision after June 2022; IEC 62368-1's corrected-version note; IPC-2221's
current revision; JEDEC JESD47 or any other JEDEC document; US export-control rules on
semiconductors; ST, Raspberry Pi and Lattice datasheets; CMSIS-DAP specification. KEV feed: not
read in this run; no KEV or CVE fact is stated.

What it changes for us, if the secondary rows hold:
- The catalog's two standards are product-safety and emissions standards for finished audio/video
  and IT equipment. They say something about a boxed product on a desk; they do not describe
  "board-level design, test, and bring-up", and neither appears in the design folder. A development
  board's own path (what an evaluation kit must and need not meet in the EU and the US) is unread.
- EN 55032 without an edition is ambiguous: the 2012 edition left the EU list in 2022. If the
  catalog or a datasheet cites it, it should cite `EN 55032:2015 + A11:2020` and the date read, and
  the post-2022 list has to be read first.
- IEEE 1149.1-2013 is inactive-reserved with a revision open. A design note that says "JTAG
  boundary scan per IEEE 1149.1" should name the edition.
- The CRA question matters most for this domain and is exactly the one not answered today: an MCU
  or FPGA "with security-related functionalities" may be an important product in its own right.
  No document here should state a class until the annex and 2025/2392 are read raw.
- Chips Act 2.0 is a proposal; the catalog's "Sovereignty" theme cannot lean on it as law.

## 5. Hardware use case (selected)

Board bring-up record on the STM32F4 class: the eos BSP validation runner is built by CI for the
STM32F407, started on EoSim's `stm32f4` platform, and prints one line per check (GPIO read-back,
UART, ADC, timer) in a fixed format that a host script turns into a pass/fail bring-up record;
the same binary is what a developer flashes first to a new MCU board through its SWD header.
Not included: the custom chips of the datasheet (eMCU-Ultra as silicon, eASIC-Vision, ePMIC-Multi,
eAI-Accel, eRF-Chip); the FPGA board (Track 2's FP phases own that path, and EPU's source is not
published); ePCB-Proto; probe firmware (the EoS Probe S3 has none); boundary scan; any bench run
(no board here has been manufactured). No STM32F411 descriptor exists in eos, so the CAD board
EoS STM32 64 is not the target; the runner is built by nothing today (eos #329); EoSim checks
boot only; not assessed against IEC 62368-1, EN 55032 or the CRA; nothing here is supported.

Pipeline stage: selected (by av_grogu, 2026-11-30). Why this and not the catalog's product: the
catalog names an "MCU platform board" called eMCU-Ultra, and the folder holds a one-line chip of
that name with no design. The catalog's blurb, though, names a job — design, test and bring-up at
board level — and the stack has the two halves of that job lying apart: 21 board designs in eCAD
with no firmware tied to them, and one bring-up runner in eos that nothing builds. The use case
joins them at the smallest point, on the self-check set's STM32 class (STM32F407). The reference
design's name and the use case therefore differ; eCAD #127 and G-SEM-03 carry that (the catalog
is www, Srikanth's: reported, not filed).

## 6. Seams found

1. The catalog's reference design leads to a one-line chip; the folder documents another product
   — stage 1. Filed: eCAD #127. (Same pattern as #107, #117, telecom.)
2. The only on-target bring-up test is compiled by nothing and has results that cannot fail —
   stage 4, 5. Filed: eos #329.
3. A board design in eCAD and a board descriptor in eos do not point at each other: the STM32 CAD
   board is an F411RE (0 files in eos), the iCE40 board exists for a SoC whose source is not
   published, the probe has no firmware — stage 1, 2, 4.
4. The simulator's board test stops at "booted" — stage 4.
5. The electronics regulatory-path file names a body as a standard, and the catalog's standards
   are not in the folder at all — stage 1, 6.
6. FPGA census (Track 2, FP1), observation only: the org's one iCE40 board design sits in eCAD
   with a restricted licence and no gateware in any repository I can read; EoSim models the part
   as an rv32i QEMU `virt` machine. Not a proposal of mine today; noted for the FP1 owner.

## 7. Growth proposals (section-8 shape)

G-SEM-01 — Bring-up record: a BSP runner that is built, can fail, and runs in the simulator
1. Name: `boards/validation` made real — a CI cross-build target for the runner; every result a
   check that can fail (or printed as "manual", never PASS); one fixed line format
   (`BSP <check> PASS|FAIL|SKIP <value>`); a host script that turns a UART capture into a record;
   an EoSim `stm32f4` test that runs it and reads the lines.
2. Kind: feature. 3. Seam: "first power-on: is my board alive, and what exactly failed?" · 4, 5.
4. Layer: API (the runner exercises the HAL contract and nothing else); an MCP tool may read the
   record through EoSim afterwards, not before.
5. Home: eos (runner, build target, script) + EoSim (one test).
6. Depends on: eos #329; whether EoSim's `stm32f4` platform models GPIO IDR, ADC and TIM2 well
   enough for the checks to mean anything (not read — decides Ready); G-DX-01 (board truth table)
   as the place the record's result is shown. 7. Size: M.
8. Evidence: section 3 — `bsp_test_runner.c` lines 6-7, 99, 103; 0 references outside the folder;
   `platforms/stm32f4/tests.yml`. Seam 4 · Ready 4.

G-SEM-02 — CAD board ↔ OS descriptor table
1. Name: a generated table in eCAD `boards/README.md` (or `boards/eos/README.md`): for each of the
   21 `boards/eos` designs, the eos board descriptor, eBoot port and EoSim platform that match its
   chip, or "none"; first three "none"/partial rows stated plainly (STM32F411RE, iCE40UP5K,
   ESP32-S3 probe without firmware).
2. Kind: docs + tool. 3. Seam: "I can see the board design; does the OS run on that chip?" · 1, 2.
4. Layer: API (board descriptors are the contract; no MCP).
5. Home: eCAD-Hardware-Products (table) reading eos `boards/*.yaml`; extends G-DX-01 and G-TEL-02.
6. Depends on: G-TEL-02 (one name, one chip); the boards' licence (contributors' designs, all
   rights reserved — a generated table beside them changes none of their files; confirm with the
   designers before touching a board README); eCAD #28 / #55 owners (srpatcha, Kartikey1306).
7. Size: S. 8. Evidence: section 3, first two bullets. Seam 3 · Ready 4.

G-SEM-03 — Electronics document set made consistent
1. Name: eElectronics documents: say which product is the reference design (eCAD #127);
   `docs/regulatory_path.md` rewritten with real standards, edition and read date for each
   (EN 55032:2015 + A11:2020 pending a read of the post-2022 list; IEC 62368-1:2023; the CRA
   class question stated as open until the annex is read); a catalog proposal for the standards
   list and the reference-design note.
2. Kind: docs. 3. Seam: a reference design a reader cannot map to a product; a regulatory table
   that names no usable standard · 1, 6.
4. Layer: neither. 5. Home: eCAD-Hardware-Products (+ www catalog proposal, Srikanth's).
6. Depends on: eCAD #127; raw re-reads of section 4 (CRA Annex III/IV and 2025/2392 first).
7. Size: S. 8. Evidence: sections 2 and 4. Seam 3 · Ready 3.

## 8. Outputs (three destinations)

- This brief. - STATE register: semiconductors -> selected, mine. - Backlog rows 68-70.
- Issues: eos #329, eCAD #127. Neither claimed.
- Queued, not filed: `tools/catalog/taxonomy.json` names eElectronics directories that do not
  exist (purpose of the file unread); `regulatory_path.md` row "Quantum | IEEE 802.1Q (timing)"
  (802.1Q is the bridging standard; what was meant is unread); the eASIC-Vision power script has
  no limit to fail against (same shape as eCAD #126's script finding); the electronics README
  gives "JEDEC" and "IEEE" as a "Key Standard".
- Raw re-reads owed (added today): CRA Annex III and IV and Implementing Regulation (EU)
  2025/2392; EMC implementing decisions after June 2022; IEC 62368-1 corrected version 2025-08;
  Chips Act 2.0 proposal text; the evaluation-kit position under the EU EMC rules and FCC Part 15.
