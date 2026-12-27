# Domain step — edge AI (roster index 32), 2026-12-27

Signed: av_grogu · run 2026-12-27 main

Third visit basis: briefs/2026-11-21-domain.md. Product eTML-100, use case IMU anomaly detector. Stage: stays **selected**. No bundle, nothing supported.
"Worker read" = a research worker opened the page and quoted it; I did not. "Mine" = I ran or read it.

## 1. State of the art
- MLPerf Tiny v1.4 (2026-07-07) still has an anomaly-detection autoencoder on ToyADMOS: https://mlcommons.org/2026/07/mlperf-tiny-v1-4-results/ (worker read). Target 0.85 AUC, from a table labelled v1.1; the v1.4 rules were not read. ToyADMOS is machine *sound*: the figure would test the runtime, not motion detection.
- CMSIS-NN 8.0.0 (2026-08-21) and ExecuTorch v1.5.1, which updates to it (worker read, stored copies). LiteRT for Microcontrollers: not read.
- Nordic nRF54LM20: Cortex-M33 with a neural unit (worker read). Currents and coin-cell fitness not read.

## 2. Rules
- CPSC part 1263 (coin cells): the filing says effective 2027-02-13 "unless CPSC receives a significant adverse comment" (worker read, public-inspection copy). Whether one arrived: unknown.
- EU 2022/30 (radio cybersecurity) is repealed by 2026/339 "with effect from 11 December 2027": https://eur-lex.europa.eu/eli/reg_del/2026/339/oj/eng (worker read). Closes the November question.
- CRA reporting has applied since 2026-09-11, 24 h early warning and 72 h notification: https://digital-strategy.ec.europa.eu/en/policies/cra-reporting (worker read).
- AI Act amendment (EU) 2026/1744: not read.

## 3. What the tree has
- eAI, mine: a missing model file loads and then answers canned text at confidence 0.95; a wrong manifest hash is ignored (eAI #423). Sensor input is ignored: {0,0} and {9,-9} give the same answer (eAI #424). An int8 matrix multiply returns UNSUPPORTED.
- Correction to November: eAI does run real float32 dense layers from its own file format. It returns only the best class as text, so no reconstruction error (read by me in runtime.c).
- EoSim, mine: nrf5340 passes 32-bit Arm code a Cortex-M33 cannot run and fails real Thumb code (EoSim #470). 43 of 60 native Arm platform files mention a Cortex-M core.
- eos boots a Cortex-M33 with FPU on QEMU in CI (sim/qemu_cortex_m33, mps2-an505; worker read): the first target for this use case. STM32U5 is in no repository (worker grep).
- Hardware #94 (12 months stated, script says 33 days) and #95 (microphone, height) still stand (worker ran). EoSim #95 is fixed.

## 4. Next need
One autoencoder that takes samples in and gives numbers out, booted on eos's Cortex-M33 QEMU target. Not EoSim yet.

## 5. Proposals (prefix G-TML- grepped; 04 and 05 were unused)
**G-TML-04** 1. Numeric input and output for the eai_min runtime: sample buffer in, output vector out, length checked, model hash checked on load. 2. component. 3. A sensor model cannot be fed or read · stages 3, 5. 4. API; MCP not needed on the device. 5. eAI. 6. eAI #423, #424; reuse the hash helper of PR #213. 7. S. 8. §3. Seam 4 · Ready 4.
**G-TML-05** 1. First proof: a float32 autoencoder on eos's Cortex-M33 QEMU target in CI, with a normal and an abnormal trace. 2. feature. 3. No model of ours has run on the core the product uses · stages 4, 5. 4. API. 5. eos (test), eAI (runtime). 6. G-TML-04. 7. M. 8. §3. Seam 4 · Ready 2.

## 6. Not done
AI Act text; LiteRT; CPSC outcome; board current figures; KEV.
