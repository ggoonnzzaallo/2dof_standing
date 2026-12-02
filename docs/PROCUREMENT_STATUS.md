# Procurement history — 1 October 2026

**V1 wrap-up, 7 November 2026:** the parts have arrived and the robot has operated. The current Rev C design packages **one purchased Pololu**, leaving one spare. Current roles are in the [build BOM](../BOM.md); the dated ordering table below preserves the original receipt record, not present delivery status. Exact total delivered cost is still not recorded.

**Historical Rev B update, 30 October 2026:** the two purchased Pololu 2810 boards were temporarily unused spares. The battery pigtail and existing servo plugs remain in use; no new part is required for the direct-battery rewire. The receipt totals below remain actual spending, not refunded/subtracted costs.

The user reports **all Rev A robot components ordered**. The later opposed-pivot CAD revision adds two bearings and two dowel pins that have **not** been reported ordered. This records what is known from the conversation; it is not a delivery or inspection record. Do not reorder parts solely because a historical sourcing page still has purchase links.

| Component | Reported status | Evidence and remaining check |
|---|---|---|
| PTK 7465 MG servos, two | Installed | The 1 October Amazon order from PTKservo shows two 13 g-class micro digital servos at $14.77 each, $0 shipping and $2.92 tax, for **$32.46 total**. Supplier dimensions and spline details remain unverified. |
| E-flite EFLB5001S25, 500 mAh 1S 25C LiPo | Two ordered | User supplied a checkout image showing two units, $28.97 total with shipping. Check connector polarity and cell condition on arrival. One cell is used in the robot; the second is spare. |
| Pololu 2810 LV Mini MOSFET Slide Switch | Two ordered, backordered | User supplied a sales-order image showing two units. One is used; one is spare. |
| Pololu 2181 male JST-RCY lead | Two ordered, backordered | Same sales order. One is used; one is spare. The Pololu order total for both product lines was $23.44 with shipping and tax. |
| XIAO nRF52840 Sense and remaining consumables/fasteners | Ordered, per user's overall report | The 7 October DigiKey receipt confirms two standard **Sense** boards (102010469) at $15.90 each, plus two $0.25 header packs. Total was $42.59 including shipping, tax and tariff. One Sense board is installed with the headers removed. Other consumables and fastener costs are still unrecorded. |
| MR83ZZ bearings, two; 3 × 12 mm dowel pins, two | **Proposed; not ordered** | New opposite-side pivot supports. Review the [revised CAD](../cad/README.md) and measure actual servo/horn spacing before purchase; direct candidate links are in the [BOM](../BOM.md). |

The **known checkout totals** are $23.44 (Pololu), $28.97 (two batteries), $42.59 (DigiKey) and $32.46 (Amazon servos), or **$127.46**, including spares. The receipts cover **$79.63** of parts installed in one robot. Filament, fasteners and wiring consumables remain estimated. See the [historical cost benchmark](../BOM.md#historical-cost-benchmark) for the calculation. Do not publish personal details from order screenshots in this repository.

## Historical pre-assembly checklist

1. Photograph or measure the received PTK servo's label and dimensions, spline and supplied horn/center screw. Also measure the battery and connector against the new centered tunnel. The early concept used fit coupons and a provisional servo envelope; those obsolete files have been removed. Use the [current complete CAD](../cad/README.md) for new builds.
2. Confirm connector polarity with a multimeter before connecting the battery. Keep motor current off XIAO power traces; the battery feeds the XIAO and, separately through Pololu 2810, both servo power wires.
3. Characterize one servo, then both, at battery voltages near 4.2, 3.8 and 3.6 V. Record current, voltage sag, travel, unloaded and loaded step response, and whether a scripted rise succeeds. The reference robot's one-cell success is useful evidence, but the PTK servo is not guaranteed by a published 1S rating.
4. Update the servo ranges in `sim/` from the measured PTK data before substantial RL training. The current numbers are placeholders and should not be treated as measured PTK performance.
5. Implement and verify firmware servo cutoff, USB charging interlock and charge-current configuration before relying on in-robot charging or unattended operation. PWM shutdown, charge-current selection and motion guards have since been implemented in the controller. Full electrical charging/idle-current characterization remains unrecorded; see current operating instructions.
