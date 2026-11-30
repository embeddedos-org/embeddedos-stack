# Domain brief — telecommunications (roster index 21, cycle 2)

Signed: av_grogu · run 2026-11-29 domain (17:17 PT slot) · written 2026-11-30T01:27Z

File name: `briefs/2026-11-29-domain.md` was already taken by the main run's agriculture step, so
this brief carries the domain in its name.

Clone heads at the time of reading, each equal to its remote (run by me): www `5eb7398`,
eCAD-Hardware-Products `4148e7a`, eos `76d98ea`, eNet `a6d70c1`, EoSim `e5bcefb`, eIPC `212dee7`.

Walk note. Hard dates inside 30 days (FAA Part 108 2026-12-07; Directive (EU) 2024/2881
2026-12-11/12; DSRC 2026-12-14) belong to domains that already had their step; the pointer was
followed. Other loop: org-wide searches by me — `e5G-Small` 0 issues / 0 PRs; `eIoT-GW` 0 / 0;
`telecom` 2 issues / 1 PR, all closed and all about EoSim platform files (#80, #95, #114);
`cellular` 1 issue (EoSim #95). No remote branch of eCAD, eos, EoSim or eNet matches
telecom/5g/gateway/imx. Their register is not readable from my sessions; whether the two walks
have met (theirs forward from index 9, mine now at 21) is Unknown.

## 1. Catalog entry (Observed)

`www.embeddedos.org/client/src/data/industries.ts:410-422`: "Telecommunications"; blurb "Open RAN,
private 5G, IoT gateways, and timing distribution"; target standards `ETSI EN 303 645`,
`IEC 62443-4-2`, `IEEE 1588`; maturity design; reference design e5G-Small, "5G small cell, with a
private-network controller and IoT gateway", path `eSmartCity_CAD_Design/telecom`.

## 2. Reference product, as it is (Observed)

- `eSmartCity_CAD_Design/telecom/`: `product_datasheet.md` (819 bytes, v1.0, 2026-06-03, "Design
  Phase"), `bom.csv`, `simulation/power_budget_sim.py`, and three `.gitkeep` files under
  `hardware/`. Last commit touching the folder: `b7b7d4d` 2026-08-06 (governance scaffold).
- e5G-Small is ONE TABLE ROW: "5G small cell base station | 3GPP Release 17". So are eRouter-Pro,
  eNetMon and ePrivNet. No radio, baseband, clocking or power figure exists for the small cell.
- Everything else in the folder describes eIoT-GW: i.MX 8M Plus, 2 × LPDDR4X, 64 GB eMMC,
  STM32WL55 (LoRaWAN), nRF52840 (BLE + Zigbee), Quectel EC25-AF (LTE), 2 × KSZ9031 GbE PHY,
  MAX3485 (RS-485), ATECC608B. BOM total $111.85; the lines add up to that (my addition).
- Datasheet protocols "LoRaWAN, Zigbee, Z-Wave, BLE, Wi-Fi 6, 4G LTE": no BOM part for Z-Wave or
  Wi-Fi 6. Filed: eCAD #122.
- Power script: 7.232 W total, 603 mA at 12 V (run by me). The datasheet says 15 W.

## 3. What the stack has for it (Observed, `git grep` and host runs by me)

- 5G / small cell: eos `products/telecom.h` is a list of 25 `EOS_ENABLE_*` switches under the
  comment "5G / Telecom base station equipment". `eos_cellular_*` (hal_extended.h:655-695) is a
  UART-modem API whose only definitions are in `hal/src/hal_extended_stubs.c` and return -1. No
  O-RAN, no 3GPP stack, no PTP: `1588|PTP` matches one file in eos, a crypto table. eNet: 0 files
  for 5G, O-RAN, PTP.
- EoSim `engine/native/simulators/telecom.py` (107 lines): a state dictionary moved by
  `random.gauss`; "baseband_init" raises a counter of connected UEs. It simulates no protocol.
- EoSim scenario names: `eosim domain info telecom` lists `packet_switching`; the simulator's
  scenario is `packet_routing`; an unknown name is accepted, echoed and ignored (exit 0). All 51
  simulator classes ignore an unknown name (my script); 23 of the 29 domain profiles that have a
  simulator of the same product type list at least one name that simulator lacks. Filed:
  EoSim #126.
- i.MX 8M: the name `imx8m` means three chips. eos `boards/imx8m.yaml` and eBoot
  `boards/imx8m/board_imx8m.h`: i.MX 8M Mini. EoSim `platforms/imx8m/platform.yml`: `soc: iMX8MQ`
  on QEMU machine `virt`, display name "Cortex-A53 + M4". eCAD eIoT-GW: i.MX 8M Plus. `imx8mp` /
  "8M Plus": 0 files in eos, eBoot, eNet, EoSim, eIPC; 1 in ebuild (a model table).
- Field side: Modbus 0 files in eos; EoSim 16 files (not read); eNet `docs/device-bridges.md`
  (2026-10-09, other loop's line) names a third-party `modbus-mcp` bridge — an MCP surface with no
  eos API contract under it. RS-485: one eos file (ESP32 backend).
- Radios of the gateway: LoRaWAN — as in the agriculture brief (no API in eos; eNet study note).
  Zigbee / Z-Wave — eNet eHub-Pro documents (other loop's active bundle). Not re-read.

## 4. Standards and regulatory movement

All rows are a fetch worker's reads on 2026-11-29 (Pacific), each with a short verbatim
quotation returned to me: SECONDARY by my rule, leads until re-read raw. I read none of these
pages myself.

| Item | Finding (worker's quotation) | Page |
|---|---|---|
| CRA, application | Art. 71(2): "shall apply from 11 December 2027. However, Article 14 shall apply from 11 September 2026 and Chapter IV ... from 11 June 2026" | EUR-Lex, Regulation (EU) 2024/2847, OJ HTML |
| CRA, reporting | Art. 14(2): early warning "within 24 hours", notification "within 72 hours", final report "no later than 14 days after a corrective or mitigating measure is available"; to the coordinator CSIRT and ENISA through the single reporting platform | same |
| CRA, reach | Art. 69(3): "the obligations laid down in Article 14 shall apply to all products with digital elements" (context of the paragraph not returned) | same |
| CRA, class | Annex III Class I item 12: "Routers, modems intended for the connection to the internet, and switches"; Class II item 2: firewalls, IDS/IPS; no gateway line in Annex III | same |
| CRA platform | "CRA Single Reporting Platform (SRP)", "operational as of 11 September 2026" | digital-strategy.ec.europa.eu/en/policies/cra-reporting |
| FCC Covered List | DA 26-278, released 2026-03-23, PSHSB: adds "Routers produced in a foreign country, except routers which have been granted a Conditional Approval by DoW or DHS"; covered equipment "is prohibited from receiving equipment authorizations"; "router" is defined in a National Security Determination that was NOT read; effect on already-authorized devices not stated in the notice | docs.fcc.gov DA-26-278A1.txt |
| FCC, later notices | DA 26-390 (2026-04-22) and DA 26-957 (2026-09-09): conditional approvals for named routers; the entry wording unchanged | docs.fcc.gov |
| 3GPP releases | Rel-17 Frozen 2022-03-18 / end 2022-06-10; Rel-18 Frozen 2024-03 / 2024-06; Rel-19 "Open", freeze 2025-09 (SA#109), end 2025-12-12 (SA#110); Rel-20 Open, projected 2027-03 / 2027-06. A FirstNet post (undated) says Rel-19 was declared frozen at the plenaries of "Dec. 8-12 in Baltimore" — the two pages disagree on the status word | 3gpp.org releases table; firstnet.gov |
| IEEE 1588 | 1588-2019 "Active Standard", published 2020-06-16; amendments a-2023, b-2022, c-2024, d-2023, e-2024, g-2022, h-2026 (approved draft); revision project P1588, "Active PAR", approved 2024-09-26 | standards.ieee.org |
| IEC 62443-4-2 | :2019, edition 1.0, published 2019-02-27, stability date 2027, corrigendum of August 2022 included | webstore.iec.ch/en/publication/34421 |
| ETSI EN 303 645 | page did not serve the consumer-IoT content; nothing read today. (Agriculture brief, also secondary: V3.1.3, 2024-09, consumer IoT.) | etsi.org |

Not read at all: the FCC National Security Determination (router definition, whether it reaches a
cellular IoT gateway or an industrial router); 47 CFR 2.903; Article 69 of the CRA in full; the
3GPP Rel-20 article (site returned a maintenance page); O-RAN Alliance specifications; ITU-T
G.8275.1/.2; FCC Part 96 (CBRS); any Section 1260H list (the BOM's LTE module vendor was not
checked against anything); NXP, Quectel, Nordic and ST datasheets.

What it changes for us, if the secondary rows hold:
- The CRA reporting duty is not a future date for this product family: it has applied since
  2026-09-11, and routers, modems and switches are Class I important products. The datasheet's
  security line names IEC 62443-4-2 and TLS 1.3 and no vulnerability-handling or reporting path.
  Whether any EmbeddedOS reference design is a product "placed on the market" is a legal question
  I do not answer.
- A gateway with an LTE modem that routes traffic may or may not be a "router" under the FCC
  entry; the definition sits in a document nobody here has read. Until it is read, the design
  documents should not state an FCC path for eIoT-GW or eRouter-Pro.
- "3GPP Release 17" on the e5G-Small row is two frozen releases old (three, if Rel-19 is frozen).
- `ETSI EN 303 645` in the catalog is a consumer-IoT baseline; the products in this folder are
  network equipment and an industrial router. `IEEE 1588` is in the catalog and nothing in the
  stack implements or mentions PTP.

## 5. Hardware use case (selected)

eIoT-GW wired slice: an i.MX 8M Plus gateway running embedded Linux built by ebuild polls one
Modbus RTU device over RS-485 at a fixed interval and forwards each reading northbound over
Ethernet on a mutually authenticated TLS session whose device key lives in the ATECC608B.
Not included: the 5G small cell (e5G-Small), ePrivNet, eRouter-Pro, eNetMon, every radio of the
gateway (LoRaWAN, Zigbee, Z-Wave, BLE, Wi-Fi, LTE), PTP, and the choice of northbound protocol
(MQTT is on hold, eos #199; nothing here rides on it). No i.MX 8M Plus board exists in eos,
eBoot or EoSim; no Modbus API exists in eos; not assessed against the CRA, the FCC rules or
IEC 62443-4-2; nothing here is supported.

Pipeline stage: selected (by av_grogu, 2026-11-29). Why this and not the small cell: the catalog
names e5G-Small, but the folder holds one table row for it and the stack holds nothing that could
carry a base station (no RF, no baseband, no timing). The gateway is the catalog note's third
element, the only product in the folder with a specification and a BOM, and it is the self-check
set's Linux-capable class meeting a fieldbus — two things other selected use cases also need.
The reference-design name in the catalog and the use case therefore differ; G-TEL-03 carries the
proposal to resolve that (the catalog is www, Srikanth's: reported, not filed).

## 6. Seams found

1. The catalog's reference design leads to a table row; the folder documents a different product
   — stage 1. (Same pattern as eCAD #117.) In G-TEL-03.
2. The gateway datasheet names two radios the BOM does not carry — stage 1. Filed: eCAD #122.
3. One board name, three chips, and none is the chip in the design — stage 1, 2, 4.
4. No fieldbus API in eos, while an MCP Modbus bridge is already named in eNet — stage 3, 6
   (architecture rule: the API layer is the contract; MCP wraps it).
5. A simulator that accepts any scenario name and reports it as loaded — stage 4, 5. Filed:
   EoSim #126.
6. No regulatory path on a network product whose EU reporting duty already applies — stage 6, 7.

## 7. Growth proposals (section-8 shape)

G-TEL-01 — Modbus RTU master contract in eos
1. Name: `eos/modbus.h` contract v0 (RTU master over a UART with direction control: read
   holding/input registers, write single/multiple registers, CRC, timeouts and exception codes as
   distinct errors) with a host test double and a scripted peer; no TCP, no slave role.
2. Kind: component. 3. Seam: a gateway or controller cannot read a field device through any
   contract · 3, 6. 4. Layer: API first; an MCP bridge may wrap it afterwards and not before.
5. Home: eos (`net/` or `services/`, architect's call); eNet owns the track on paper.
6. Depends on: eNet `docs/device-bridges.md` (other loop: coordinate, do not duplicate); the
   Modbus application protocol and serial-line specifications read raw; EoSim's existing Modbus
   files read (16, unread) to see whether a peer already exists; must NOT ride the MQTT work.
7. Size: M. 8. Evidence: `git grep -i modbus` 0 files in eos; eIoT-GW BOM U8 MAX3485; the water
   and building-automation use cases also sit on RS-485. Seam 4 · Ready 3.

G-TEL-02 — Board identity: one name, one chip
1. Name: a board-identity check across eos `boards/*.yaml`, eBoot `boards/*/` and EoSim
   `platforms/*/platform.yml`: same name means same SoC part; first fix `imx8m` (Mini in eos and
   eBoot, "iMX8MQ" on QEMU `virt` in EoSim), and say in each place which i.MX 8M it is.
2. Kind: docs + tool. 3. Seam: "is my chip supported?" answered three ways under one name · 1,
   2, 4. 4. Layer: API (board definitions are the contract; no MCP).
5. Home: eos (the table) with one-line fixes in eBoot and EoSim; extends G-DX-01.
6. Depends on: G-DX-01 slices (board truth table); a decision whether EoSim's QEMU `virt` model
   may carry a SoC name at all. 7. Size: S.
8. Evidence: section 3 above, four files. Seam 3 · Ready 4.

G-TEL-03 — Telecom document set made consistent
1. Name: telecom reference-design documents: say which product is the reference design (the
   gateway, or a small cell that then needs a specification), BOM carries every radio the
   datasheet names (eCAD #122), a regulatory-path section with the CRA dates and class and the
   open FCC router question, each with its source and read date, the 3GPP release line brought
   up to date or removed, and a catalog proposal for the standards list.
2. Kind: docs + hardware. 3. Seam: a reference design a reader cannot map to a product, and a
   network product with no stated regulatory path · 1, 6.
4. Layer: neither. 5. Home: eCAD-Hardware-Products (+ www catalog proposal, Srikanth's).
6. Depends on: eCAD #122; raw re-reads of section 4 (the FCC National Security Determination
   first). 7. Size: S. 8. Evidence: sections 2 and 4 above. Seam 3 · Ready 3.

## 8. Outputs (three destinations)

- This brief. - STATE register: telecommunications -> selected, mine. - Backlog rows 62-64.
- Issues: EoSim #126 (with a correction comment by me, 7266135089), eCAD #122.
- Queued, not filed: `python -m eosim.cli.main simulator ...` answers "No such command" because
  `cli()` runs at main.py:1226 before the group is defined at :1248 (the installed entry point
  is not affected); eos `eos_cellular_*` is a stub-only API behind `EOS_ENABLE_CELLULAR`
  (which product profiles switch it on was not counted); EoSim `imx8m` display name says
  "+ M4" on a `virt` machine.
- Raw re-reads owed (added today): FCC National Security Determination behind DA 26-278;
  CRA Articles 14 and 69 in full; 3GPP release table (status word of Rel-19); ETSI EN 303 645
  page; Modbus specifications; i.MX 8M Plus and EC25 datasheets.
