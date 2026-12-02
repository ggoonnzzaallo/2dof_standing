# V1 build BOM — PTK 7465 MG, one Pololu

Current documented build, 7 November 2026. Parts have been assembled and operated; original purchase records are in [procurement history](docs/PROCUREMENT_STATUS.md). This table describes the final architecture. Earlier generated bearing/pin concepts are not a confirmed as-built shopping list.

| Component | Used in one robot | What it does | Recorded source/status |
|---|---:|---|---|
| PTK 7465 MG, three-wire positional servo | 2 | Drives the lower and upper joint. Internal position control, ordinary PWM commands; no position telemetry to the XIAO. | Purchased from PTKservo on Amazon on 1 October 2026. Two at $14.77 each before tax, **$32.46 delivered** for the installed pair. Same model family as the [reference robot](https://homemadegarbage.com/rl13). |
| Seeed XIAO nRF52840 Sense, SKU 102010469 | 1 | Runs the actor and PWM. Its onboard IMU senses base motion; ADC estimates battery voltage; USB-C charger charges the cell. | DigiKey order confirmed: two at $15.90 each before shipping, tax and tariff. One is installed, with headers removed and wires soldered directly. [Manufacturer guide](https://wiki.seeedstudio.com/XIAO_BLE/). |
| E-flite EFLB5001S25, 500 mAh 1S 25C LiPo, JST-RCY | 1 | Supplies the controller and both servos. | Two purchased; one spare. Recorded two-pack order: **$28.97 delivered**. [Manufacturer listing](https://www.horizonhobby.com/product/1s-3.7v-500mah-25c-li-po-battery-jst-rcy/EFLB5001S25.html). |
| Pololu 2810 LV Mini MOSFET Slide Switch | 1 | Disconnects battery positive from the shared controller/servo bus. | Two purchased; one packaged, one spare. [Pololu documentation](https://www.pololu.com/product/2810). ON/SW pads unused. |
| Pololu 2181 male JST-RCY lead, 10 cm | 1 | Battery mating lead: positive to Pololu VIN, negative to common ground. | Two purchased; one spare. [Product](https://www.pololu.com/product/2181). Combined switch/lead order: **$23.44 delivered**. |
| Final printed arm parts | 1 set | Base/lid servo frame, middle structure and horn bracket, upper structure and horn bracket. | Use the [user's final Onshape geometry](cad/onshape_import/README.md), not the older generated concept. |
| Under-base cup and lid | 1 each | Locates battery, XIAO and Pololu; contains wiring and exposes USB/slider. | [C3 print ZIP](cad/electronics_pod/rev_c3_print_fit.zip): reprint cup only if retaining C2 lid. C2 fit approved; separate C3 approval not recorded. |
| M2×10 screws, self-tapped into plastic | 2 for enclosure | Attaches lid to cup; no nuts or inserts. | User-confirmed existing hardware; 2.0 mm blind bores match the working model baseline. |
| Servo/horn mounting screws and OEM horn center screws | Existing arm set | Secures servo bodies, printed horn brackets and supplied horns. | Already assembled. Exact final count/lengths outside the enclosure were not inventoried; do not substitute the old concept's fastener estimate. |
| Thin insulating PSA | As needed | Holds the PCBs on low lands and locates the battery without compressing its pouch. | Bench supply; boards use locating stops. |
| Insulated wire, solder, flux and heat shrink | As needed | Four-way switched-positive bus J1, five-way ground bus J2 and two PWM signal paths. | [Complete twelve-branch wiring](electrical/FROM_SCRATCH.md). Keep motor current off XIAO PCB power traces. |
| USB-C data/power cable | 1 | Programming, optional Mac controls and onboard charging. | Existing bench cable; plug must seat through the enclosure aperture. |

Lower servo signal is **D8 / 8**; upper is **D7 / 7**. Neither servo is supplied from XIAO 3V3 or VBUS. No external IMU, boost converter, servo-driver board or separate charger is part of this build. Capacitors/resistors were diagnostic options, not required installed parts.

## Historical cost benchmark

The four confirmed orders total **$127.46**, including spare parts and unused header packs. The portion allocated to parts installed in one robot is **$79.63**.

| Installed parts covered by receipts | Allocated cost per robot |
|---|---:|
| E-flite battery | $14.49 |
| Pololu switch and battery pigtail | $11.72 |
| XIAO nRF52840 Sense | $20.97 |
| Two PTK 7465 MG servos | $32.46 |
| **Documented installed subtotal** | **$79.63** |

The two battery and Pololu orders each supplied parts for two robots, so the allocation is half of each delivered order total. The $42.59 DigiKey order included two XIAO boards and two unused header packs. Shared shipping, tax and tariff are allocated in proportion to the merchandise subtotal, then split across the two boards. The subtotal is rounded after summing the unrounded amounts.

Allow **$82.63–85.63** for one previous-build material set, including an estimated $3–6 for filament, fasteners and wiring consumables. Assembly labor, setup prints and tools are outside this material benchmark.

## Historical concept parts

Two MR83ZZ bearings and two 3×12 mm dowel pins were proposed for an early generated opposed-pivot design. Their purchase/use was never confirmed. They are not assumed to be in the final Onshape build, and the old generated arm/coupons are retained as [historical CAD](cad/README.md). Likewise, the earlier FT90M estimate is [historical](docs/FT90M_BOM_HISTORY.md).

## Power and charging

One cell directly supplies both servos through the Pololu and bus. Physical operation has been demonstrated, but rated 1S servo performance, load/current margins and full charge termination through the switch remain uncharacterized. Software PWM-off does not remove servo idle load. Use [operating instructions](docs/OPERATING_INSTRUCTIONS.md) for battery-only automatic startup, USB-at-boot charging and full OFF.
