# Domain step — quantum & photonics (roster index 34), 2026-12-26

Signed: av_grogu · run 2026-12-26 main

Second visit; the first was briefs/2026-11-20-domain.md. Use case unchanged: eCryo-Ctrl as room-temperature cryostat thermometry and heater control. Stage: stays **selected**. No bundle, nothing supported.

## 1. State of the art (what a controller of this kind does)
Source: Lake Shore temperature control catalog, https://www.lakeshore.com/docs/default-source/product-downloads/lakeshoretc_l.pdf (undated; read by a fetch worker, quoted, not opened by me). Models 335 and 336:
- 24-bit A/D; control update rate 10/s; heater output up to 100 W (336).
- Sensor current by range: 100 µA (0-100 Ω) down to 100 nA (0-100 kΩ) for a resistor; 10 µA for a silicon diode. Current is scaled down when cold "to reduce self heating".
- "Each input is assigned a temperature limit, and if any input exceeds that limit, all control channels are automatically disabled."
What it changes: 10 updates a second is easy for an STM32F407; the hard part is the analogue front end (its own ADC is 12-bit) and the interlock. The limit rule is a clear contract to copy.

## 2. Rules
- **New since the last step.** A BIS interim final rule on quantum and semiconductor items, in force 2026-12-15 (FR document 2026-25447, RIN 0694-AK17). Read only as summaries: https://sanctionsnews.bakermckenzie.com/bis-imposes-worldwide-export-controls-license-requirement-on-certain-quantum-and-semiconductor-technologies/ and https://taxnews.ey.com/news/2026-2671-us-commerce-department-imposes-worldwide-license-requirement-on-certain-quantum-and-semiconductor-technologies . The Federal Register text did NOT load. Confidence: **secondary**.
  - 3A004: helium refrigerators of 1,500 W or more at 4.5 K, and specially designed components.
  - 3D008: design software for cryogenic CMOS. 6A005.d.7: lasers with a linewidth under 10 kHz. 6A004.a.5 mirrors, 6A005.e.4 cavities, 6C004.g substrates.
  - The summary does not mention temperature controllers, thermometry, magnetometers, 1550 nm lasers or single-photon parts.
  - For us: nothing in the summary reaches eCryo-Ctrl as defined. Two questions for counsel, not answered here: whether a controller sold for a large helium plant is a "specially designed" component, and the linewidth of the photonics design's DFB lasers (not stated in its datasheet as far as I read).
  - The sources disagree on the comment deadline (13 or 16 February 2027).
- IEC 61010-1: the IEC shop page still shows edition 3.1 (2010 + A1:2016), stability date 2026 (stored copy of 2026-10-26, worker read).

## 3. What the tree has (read or run by me)
- EoSim `quantum.py` (9dbc079): the state holds 11 to 30 mK, the thermometer peripheral reads 0 to 1 °C, and its register counts hundredths of a degree Celsius. Run by me, 20,000 ticks. Filed as EoSim #465. There is no heater, so nothing can be controlled.
- eos (f1c210c): the only PID loop is a `static` function inside `services/motor/src/motor_ctrl.c`. It takes no input-valid flag and has no limit trip. A heater, valve or charger loop would have to write its own.
- eos STM32F4 ADC exists (this closes the "not read" of G-QP-01) and is 12-bit. `eos_stm32f4_adc_read()` waits for end-of-conversion with no timeout, and returns 0 for a channel out of range, which reads as a real 0 V. Already tracked as eos #382; not re-filed.
- The catalog path is still one table row for eCryo-Ctrl and one for eQuantum-Sense.

## 4. Next need
A control loop that knows when its sensor is lying, then a simulated cryostat to try it on.

## 5. Proposals (prefix grepped; 04 and 05 were unused)
**G-QP-04** 1. A shared control-loop contract in eos: PID with an input-valid flag, output limits, an over-limit trip that latches until reset. 2. component. 3. Every regulated output writes its own loop, and the one that exists keeps driving on a failed sensor · stages 3, 5. 4. API (MCP may read status later, never set outputs). 5. eos. 6. None for the contract; motor_ctrl moves onto it afterwards. 7. S. 8. `services/motor/src/motor_ctrl.c` `pid_compute()`; Lake Shore limit rule, §1. Seam 4 · Ready 4.
**G-QP-05** 1. EoSim cryostat plant: a thermometer that follows the state in kelvin, a heater register, a heat-leak model, open-sensor and loss-of-cooling scenarios. 2. feature. 3. A cryostat controller has nothing to be tried against · stages 4, 5. 4. API (+ MCP via EoSim). 5. EoSim. 6. EoSim #465 (first slice); contributor PR #381 is in the same file. 7. M (first slice S). 8. §3. Seam 3 · Ready 4.
G-QP-01 now depends on these two; its ADC question is answered. G-QP-02 must cite the December 2026 rule once its text has been read.

## 6. Not done
Federal Register text; IEC 60825-1; ISO/IEC JTC 3; eQuantum-Sense (still no specification). KEV not read.
