# Rev D compact base study

[PCB envelope STEP](pcb_envelope.step) · [Compact base assembly STEP](compact_base_study.step) · [PCB design brief](../../docs/rev_d/PCB.md)

Import the PCB STEP as a part or assembly into Onshape. Import the compact base STEP as an assembly to inspect the proposed positions and hide the lid. The connectors, controls, battery and mated plugs in the study are dimensioned envelopes. Final STEP models will come from the sourced footprints in KiCad via **PCB Editor → File → Export → STEP**. [KiCad STEP export guide](https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#_3d_model_exporter_step_glb_brep_xao_ply_stl)

| Feature | Study geometry |
|---|---|
| Cup | **66 × 62 × 12 mm**, with the existing 1.2 mm wall and 1 mm ground-edge radius. The base footprint is **16.5% smaller** than the 70 × 70 mm C3. |
| Lid | 2 mm plate with the same C3 lower-servo mount and gussets. The wire opening and two M2 screw positions move with the enclosure. |
| PCB | **34 × 29 × 1.6 mm**, on 0.8 mm standoffs. USB-C, LED and slide switch share the front wall. Low-profile mated plugs face into the cup. |
| Reference battery | **59.5 × 19 × 7.5 mm** behind the PCB with stops. The right end has a nominal 3.65 mm to the wall and an opening between the stops for leads. Check whether the actual pack and JST-RCY harness can make that turn. The battery header represents a future factory-terminated pack. [500 mAh C3 pack](https://www.horizonhobby.com/product/1s-3.7v-500mah-25c-li-po-battery-jst-rcy/EFLB5001S25.html) |
| Available cable space | The nominal gap from the back of the PCB to the pack is 5.8 mm. The tallest modeled mated plug has 1.2 mm of clearance to the lid. Check plug insertion, strain relief, wire slack, through-hole pin tails and the USB cable overmold before committing to this footprint. |

The PCB's local origin is the center of the underside. In the robot frame, the origin of the lid is centered in the footprint at the cup's upper edge, the component side points along +Z, and USB faces −Y. Place the PCB origin at **(0, −15.3, −9.6) mm** in that frame. Preserve that origin when exporting the designed board so the replacement STEP drops into the same position.

This is the packaging model for schematic/layout work. The generator checks that the modeled PCB, plug and battery envelopes clear the cup and lid, and that the reused servo mount is preserved. Use the [C3 files](../electronics_pod/README.md) for the proven enclosure. Check the final Rev D footprint, mass distribution and IMU frame in MuJoCo, then run physical recovery before freezing the size.

Regenerate both STEP files from the repository root with `.venv-cad/bin/python cad/rev_d/build_packaging_study.py` using the C3 CadQuery environment.

## Short battery option

The [54 × 58 mm enclosure study](short_pack_study.step) is **23.5% smaller in footprint** than the 66 × 62 mm study, and **36.1% smaller** than the 70 × 70 mm C3 base. It uses the same 34 × 29 mm PCB envelope, front controls, 14 mm closed depth and C3 servo mount. The shorter bay reserves **44 × 20 × 8 mm for the battery body** and includes a channel on the battery's right for the lead. Move or shim the printed stops once the pack is chosen. The published dimensions of the 300 mAh Turnigy BoltX and a compact 400 mAh 1S pack both fit that body envelope. [300 mAh dimensions](https://api.hobbyking.com/en_us/turnigy-boltx-300mah-1s-3-8v-lihv-70c-high-voltage-lipo-battery-pack-w-bt2-0-connector-2pcs.html) · [400 mAh form-factor example](https://amovrobotlab.com/products/1s-3-7v-400mah-25c-lipo-battery-batteries)

The blue block reserves space for the **battery body only**. The orange block is a separate **5.8 × 9 × 6.8 mm allowance for the mated battery plug** at the PCB. The pack's actual plug, lead length and bend are pending. The study leaves **5 mm from the rear edge of the PCB to the pack**. The modeled plugs clear the pack and enclosure during a 5 mm straight withdrawal along their assumed mating axes. The case retains 2.4 mm above the 8 mm pack envelope. Check the selected connector, wire bend, print tolerances and finger access on the assembly before freezing the footprint. The 60 mm-long 450 mAh Turnigy requires the wider enclosure if laid across the back.

Prefer a qualified short pack around 380–400 mAh if it meets the price and packaging targets. The 300 mAh BoltX is a lower-capacity evaluation option. Confirm pack protection, usable capacity at the selected charge and cutoff voltages, and voltage sag with the **2.1 A design load and 3.1 A burst**. Rerun recovery in MuJoCo with the new edges and mass distribution before setting the final base size. [Power budget](../../docs/rev_d/PCB.md#first-pass-power-budget)

Regenerate this option with `.venv-cad/bin/python cad/rev_d/build_short_pack_study.py` after generating the 66 × 62 mm study.

### Pilot lid fastening

[One-fastener enclosure STEP](one_fastener_study.step) uses the 54 × 58 mm short-pack footprint. Set the lid down 2.4 mm toward the USB edge, slide it rearward under the two printed bridges, then install one **M2 × 6 mm ISO 10642 flat-head screw** at the front corner. The rear hooks prevent lift and the molded side guides locate the lid. The screw sits flush or slightly below the lid, holds down the front and prevents the lid from sliding open. To service the enclosure, remove the screw and slide the lid back toward USB before lifting.

Two printed pins locate the PCB through its Ø2.3 mm mounting holes. Two lid keepers limit lift at clear PCB edges. Printed stops locate the battery and the lid reserves space for a soft foam pad. Select the pad thickness after fitting the pack so the pouch sits without rigid preload.

The front boss has a Ø3.2 × 4.8 mm blind bore for one short **M2 × 3 mm heat-set insert**. The 2 mm lid has a Ø2.4 mm through-hole with a **Ø4.8 mm, 90° countersink** on the exposed side. Screw length is measured from the top of the flat head. Check the seated head and screw-tip clearance on the first print. [Screw dimensions](https://www.accu.co.uk/countersunk-socket-head-screws/5406-SSK-M2-6-A2) · [Insert design guide](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf#page=2)

The CAD checks the drop-and-slide path against the modeled cup, PCB, plugs and maximum-size pack. Confirm the lid print orientation and support around the hooks in the slicer. Fit the wired assembly, then check for play after repeated openings and falls on the validation unit. The two-screw version remains available in the short-pack study above.

![Enclosure top view and cross section of the flush front screw](enclosure_closure_preview.png)

Regenerate the one-fastener STEP with `.venv-cad/bin/python cad/rev_d/build_short_pack_study.py --one-fastener`.

### Single-screw horn brackets

The [PTK robot assembly STEP](single_screw_brackets.step) combines the compact one-screw enclosure with the revised middle and top links. Each removable printed horn bracket uses **one centered M2 screw** in a Ø2.5 mm clearance hole and Ø3.9 × 2 mm head recess. The mating body uses the existing Ø2 mm printed pilot diameter. Two rounded alignment keys on each bracket seat in pockets in the link body to resist twisting. The keys project 1.2 mm and have 0.15 mm nominal clearance per side. The servo body mounting and servo horn center fasteners retain their original geometry.

An M2 × 10 mm screw measured under the head gives 7 mm of nominal penetration into the 10 mm pilot. Test the existing screw's head fit, the key seating, and bracket play on the first printed set. Export the four revised link and bracket components from the assembly for printing.

![PTK robot and close-up of the centered hole and two bracket locating keys](horn_brackets_preview.png)

Regenerate the PTK robot assembly with `.venv-cad/bin/python cad/rev_d/build_arm_bracket_study.py`.
