# Rev D validation and production checklist

The **one validation robot** establishes the build, setup and test procedure for the 20 sellable units. All checks below are pending. Record the PCB revision, BOM revision, enclosure and firmware revisions, battery part number, servo source, observed results and any fixes with each run.

## Before releasing the prototype PCB

- [ ] Review the motor and charge circuits against the [calculated design budget](PCB.md#first-pass-power-budget), check exact part ratings at 1S, and verify mating connector geometry against the CAD. Keep fixture access to the motor rail, logic supply and battery.
- [ ] Confirm the exact cell's charge limits, connector polarity, protection behavior, pulse-load capability, and UN 38.3 test summary. Check carrier options for a battery installed in the robot. [PHMSA lithium battery guidance](https://www.phmsa.dot.gov/lithiumbatteries)
- [ ] Verify the current policy and filter on the candidate MCU. Record flash and RAM usage, worst-case control-loop time against the existing 20 ms period, and a repeatable flashing and recovery procedure.

## On the completed validation build

- [ ] Verify both production-intent PTKs at the servo plug at 4.2 V and near the permitted low end of the operating range. Start with 3.6 V as a characterization point, subject to the final servo and battery choices. Check loaded 60° sweep speed, usable travel and repeatability. A 20 mm drum and 150 g load gives about 0.029 N·m of static torque.
- [ ] Use the prototype fixture to check startup, paired reversals and actual recoveries at full and near-cutoff charge. Record maximum servo current and burst duration, rail and battery sag, logic resets, motor gate temperature, idle current and OFF leakage. Verify the pack, motor gate and board against these results before the batch order.
- [ ] Confirm the four switch and USB states, including switching OFF during motion and plugging USB in during motion. Check charging, LED states, full-charge termination, closed-enclosure temperature and unexpected restart behavior. Verify servo power stays off in OFF and USB modes, and cuts on low voltage or faults.
- [ ] Verify servo centering, direction, travel and clearances. Inspect the full sweep for cable pulls, pinch points, and interference. Confirm battery and PCB retention through repeated falls and USB insertion.
- [ ] Check that both single-screw horn brackets seat fully on their locating keys and stay secure through repeated reversals and falls. Inspect the screws and keys for play or damage after the test.
- [ ] Verify controlled recoveries at full and near-cutoff charge on at least two intended surfaces. Include side and diagonal positions, and test inverted starts before claiming inverted recovery. Record successes, time to settle, and failures with the starting pose and voltage. As a proposed pilot gate, require repeatable recovery within 10 seconds across the intended conditions, with no resets, gear damage or loose parts. Repeat any failed case and resolve it or narrow the product's supported conditions before release.
- [ ] Time the complete build from loose parts to boxed unit. Record rework and fixtures needed. Use the measured assembly and test time in the margin model.
- [ ] Verify the package holds the arm and keeps the switch OFF during transport. Prepare a quick-start card with charging, LED meanings and the supported surfaces. Confirm applicable US product classification, safety and EMC requirements before sale. [CPSC toy classification guidance](https://www.cpsc.gov/Business--Manufacturing/Business-Education/Toy-Safety) · [FCC equipment authorization reference](https://docs.fcc.gov/public/attachments/FCC-23-113A1_Rcd.pdf#page=2)

## For each of the 20 sellable units

- [ ] Inspect printed parts and the assembled PCB, record the unit or batch ID, then flash the released firmware and calibrate the IMU and both servo centers.
- [ ] Confirm switch and LED behavior, USB charging with servo power off, power-on startup, and a short recovery test from the supported orientations.
- [ ] Record pass/fail, any rework and the actual time. Hold the first two units for review before assembling the other 18.
- [ ] Verify box contents, quick-start card, battery installed and retained, and switch OFF before sealing.
