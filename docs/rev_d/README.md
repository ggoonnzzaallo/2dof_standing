# Rev D production pilot

Build **20 sellable robots and one validation robot**. Rev D replaces the XIAO, Pololu and hand-wired harness with one assembled controller PCB. Keep the C3 arm layout and use the standard **PTK 7465 MG**, the same non-waterproof servo used in C3. The battery and both servos plug into the new board, with no hand soldering during robot assembly.

Plan **10 white and 10 black** for the sellable batch. Offer both colors at the same price and compare sales while both are in stock.

[Controller PCB brief](PCB.md) · [Rev D CAD study](../../cad/rev_d/README.md) · [Cost and sourcing](COSTS.md) · [Validation and production checklist](VALIDATION.md) · [C3 build baseline](../../README.md) · [Controller PCB feasibility notes](../INTEGRATED_CONTROLLER_PCB.md)

## Design decisions

| Area | Rev D direction | Still to resolve |
|---|---|---|
| Servos | Two PTK 7465 MG per robot. Quote sent for **42**, including horns and screws. | Delivered quote and lead time. Confirm the exact version, harness pinout and minimum operating voltage with the supplier. Measure performance on 1S. |
| PCB | One JLCPCB-assembled board with a microcontroller, six-axis IMU, USB-C charging, power control, status LED and three plug connections. | Benchmark RP2040 with the current policy. Select parts from the assembly library and compare landed board quotes before layout freeze. |
| Battery | Use the existing 500 mAh 1S pack as the development reference. | Qualify a production pack with protection, a keyed factory plug, sufficient pulse current and an exact-part UN 38.3 test summary. |
| Mechanics | Use a [centered screw and two locating keys per horn bracket](../../cad/rev_d/README.md#single-screw-horn-brackets). Revise the enclosure to locate the PCB and battery, route leads and expose USB, switch and LED. | Check bracket fit and play, USB plug clearance, retention, pivots, cable strain relief and impact behavior. |
| Audio and aluminum | Printed pilot with visual status. | Audio and aluminum remain future options. |

### Switch behavior

| Switch | USB | User-visible behavior |
|---|---|---|
| OFF | Out | Controller and servos off. LED dark. |
| OFF | In | Charges automatically. Motor power physically off. |
| ON | Out | Runs autonomously after startup checks. |
| ON | In | Charges with motion inhibited. |

Use **amber for charging, green for charge complete or ready, and red for a fault or low-battery stop**, with the behavior explained on the quick-start card. Use charger status and USB presence for the charging indication. Hardware should cut servo power for OFF and USB insertion. The charger stays connected to the protected cell. A proposed release behavior is to require a deliberate OFF-to-ON cycle after unplugging USB while the switch was ON, so disconnecting a cable does not start motion unexpectedly. Verify that behavior on the validation unit.

## Work order

1. **Start with the calculated power budget and compact base study.** Get the 42-servo quote, battery documentation and connector drawings while schematic work proceeds. Use the existing PTKs and 500 mAh reference envelope to establish the first design.
2. **Design the PCB and enclosure together.** Benchmark inference and sensor timing. Develop the schematic, choose connector positions and check plug access in CAD. Include accessible programming and test pads. Review the assembled BOM and get a JLCPCB quote that includes fabrication, inspection, connectors and delivery.
3. **Build one complete validation robot.** Bring up power and charging first, then calibrate the IMU and servos. Run the battery, recovery, mechanical and packaging checks. Time assembly through final test and update the cost model. Use its measured mass and IMU placement to decide whether the policy needs retuning.
4. **Release the first 20.** Freeze exact part numbers, PCB/CAD revisions, firmware and calibration. Write assembly and quick-start instructions, and decide the offer, shipping regions, returns and replacement process. Build and check the first two sellable units before proceeding with the other 18. Track serials or batch IDs, component lots and pass/fail results.

The initial power budget starts PCB design now. Use the validation build to check servo current and battery sag before committing to the batch.

## Smaller arm options

The existing PTK 7465 family is about **23.9 × 12 × 26.6 mm**. The earlier FT90M is **23.2 × 12.1 × 25.25 mm**, which buys little space. TowerPro's positional SG90 and MG90S are in the same size class. The **GoTeck GS-5010MG** is a meaningful step down at **21.3 × 11.5 × 20.6 mm**. Its seller specifies **4.8–6 V**, above the direct 1S rail. [PTK 7465 family](https://www.ptkhobby.com/en/sys-pd/234.html) · [FEETECH FT90M drawing](https://www.feetechrc.com/Data/feetechrc/upload/file/20210809/6376411509095078411776244.pdf#page=4) · [GoTeck listing](https://www.amazon.com/dp/B0D76CPDWX)

The **AGFRC B05CLS** is a smaller sample candidate at **21.3 × 11.5 × 17.6 mm**, 9 mm shorter than the PTK family along the largest dimension. The 20-piece AliExpress cart came to **$10.49 each with shipping shown**, above our **$9 landed** target. Keep the PTK for the pilot unless the replacement lowers the delivered cost, including any mount and harness changes. [AGFRC catalog](https://agfrc.com/index.php?id=2455) · [Servo price checks](COSTS.md#servo-price-checks)

The B05CLS is rated **3.6–6.5 V**. The shop description claims **180° ±10°**, and its specification table and catalog both list **120° ±10°**. The recovery controller commands up to **±90°**. Published stall torque is **0.9 kgf·cm at 4.8 V**. Verify loaded travel, speed, torque and current near the low end of the 1S pack before changing the arm or selecting the part. [AGFRC specifications](https://www.agf-rc.com/agfrc-b05cls-1kg-ultra-light-coreless-digital-rc-servo-p6917604.html) · [Current controller](../../sim/enclosure_c3/upright/README.md)

The compact assembly is about **163 mm tall** in CAD. An easy height study keeps the PTKs and removes **10–15 mm from the printed tip**, for a nominal **148–153 mm**. Simulate ground reach and recovery before trying that geometry on the robot. A smaller servo reduces the joint envelope and needs a fresh horn and pivot fit check. [Arm geometry](../../cad/onshape_import/README.md) · [Compact base](../../cad/rev_d/README.md#short-battery-option)
