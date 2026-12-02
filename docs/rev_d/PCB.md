# Rev D controller PCB brief

Rev D uses one factory-assembled board in a revised printed base. The initial packaging study targets a **66 × 62 mm base** and a **34 × 29 mm PCB**. A builder plugs in the battery and two existing PTK 7465 MG servos, secures the board and closes the enclosure. Target **zero hand soldering or crimping**, **$16 landed per assembled board**, and **15 minutes from loose parts to boxed and tested robot**. [Rev D CAD study](../../cad/rev_d/README.md) · [Pilot cost assumptions](COSTS.md)

## First-pass power budget

Size the prototype from these design allowances. The C3 robot demonstrated operation on 1S. Loaded current and performance at the low end of 1S are still unverified for the production batch. [PTK's 7465 MG-D family specifications](https://www.ptkhobby.com/en/sys-pd/234.html)

| Item | Design allowance | Implication |
|---|---|---|
| Servo rail | **2 A** for simultaneous heavy loading, allocating 1 A per servo. **3 A** provisional short-pulse allowance for startup and reversals. | Size the motor gate, protection, connectors and copper with their ratings and voltage drop at 1S. At 3.6 V, 2 A is **7.2 W** during the modeled load. |
| Logic branch | Budget **100 mA drawn from the battery** for the regulator, MCU, IMU and LED. | Allow about **2.1 A** total battery current in the design load case and **3.1 A** for a coincident transient. Verify regulator headroom and the pack protection threshold. |
| Motor path drop | Target **50 mΩ** maximum round-trip from the battery mating interface to either servo port as a first-pass bound, including contacts, copper and the motor gate. | Conservatively applying all shared current to that full path gives **0.10 V** drop at 2 A and **0.15 V** at 3 A. Applying the same bound gives **0.20 W** and **0.45 W** of distributed loss. Pack and cable sag are additional. |
| Charging | **250 mA** provisional fast-charge setting for a 500 mAh pack, subject to the chosen pack and available USB input current. | At 5 V input and 3.5 V cell voltage, the charge path alone dissipates about **0.38 W** in the linear charger, plus any logic-path loss. Check temperature and charge behavior in the closed base. |

The load and transient allocations size the prototype. They do not predict runtime or establish the electrical peak of the servos. MuJoCo supplies joint motion and mechanical load estimates. Current draw and voltage sag depend on the servo drive electronics, battery, wiring and load profile. Validate the budget on the prototype with startup, paired reversals and real recoveries near full charge and near the permitted low end. [Validation checklist](VALIDATION.md)

## Inputs that affect the layout

| Input | What to confirm | What it decides |
|---|---|---|
| Servo plugs | Actual pitch, pin order, plug size, mating axis and grip space. | Select headers that accept the factory harnesses. |
| Production battery | Exact protected pack and protection limits, charge limits, keyed factory plug and polarity, lead exit, temperature-sense options, and physical fit. | Select the mating header and finalize charge settings and retention. The existing 500 mAh JST-RCY pack sets the study envelope. [Reference pack](https://www.horizonhobby.com/product/1s-3.7v-500mah-25c-li-po-battery-jst-rcy/EFLB5001S25.html) |
| Enclosure | USB-C plug overmold, switch access, LED visibility, mated plug heights, wire bends and fasteners. | Finalize the board edge and mounting holes together with the cup and lid. [CAD geometry and datums](../../cad/rev_d/README.md) |

## Schematic blocks

```mermaid
flowchart LR
  USB["USB-C VBUS"] --> CHG["1S charger with power path"]
  CHG <--> BAT["Protected 1S pack"]
  CHG --> LOGIC["Switched logic regulator"]
  BAT --> MOTOR["Default-off motor power switch"]
  MOTOR --> SERVOS["Lower and upper servo plugs"]
  LOGIC --> MCU["MCU, IMU, and status LED"]
  MCU -->|Two PWM signals| SERVOS
  USB -->|Hardware inhibit| MOTOR
  SLIDE["ON / OFF slide switch"] -->|Hardware enable| MOTOR
  SLIDE -->|Run request| LOGIC
  MCU -->|Motor enable request| MOTOR
```

- **Compute.** Start with RP2040, external QSPI flash, a clock and USB programming. Benchmark the existing actor, gravity filter and supervisor at the 20 ms policy period on a Pico before committing to the processor. Use SWD, reset and boot-recovery access for fixture programming. [RP2040 hardware reference](https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf?disposition=inline)
- **IMU.** Quote the existing LSM6DS3TR-C first to minimize firmware changes. Place it rigidly on the board with axis markings and away from high-current return paths. Compare lower assembled-cost alternatives only after checking sample rate, sensor ranges, driver support and new mount calibration. JLCPCB lists the existing IMU as Standard-only with X-ray. [JLCPCB IMU listing](https://jlcpcb.com/partdetail/LSM6DS3TR-C/C967633)
- **USB and charging.** Start from TI's BQ25185 reference design. Include USB-C sink detection, an input-current limit appropriate to the supported sources, and pack-specific charge voltage, current and temperature supervision. Use USB or the ON switch to enable the logic rail. Verify regulator headroom at minimum cell voltage. The servos draw from the protected battery through the motor gate, outside the charger SYS path. [BQ25185 datasheet and reference circuit](https://www.ti.com/lit/ds/symlink/bq25185.pdf)
- **Motion inhibit.** Motor enable requires ON, absence of USB VBUS and an explicit MCU request. OFF or live USB overrides firmware in hardware. Default to disabled at reset, boot and brownout. Control lines must not feed an unpowered servo. Check motor-rail turn-off time and restart behavior after USB removal, including firmware resets.
- **Programming and test.** Mark lower and upper outputs and battery polarity. Add fixture pads for ground, BAT, servo rail, VBUS, logic supply, SWD and motor enable. Keep the two PWM channels independent and accommodate the calibrated servo pulse range. Read battery voltage for low-voltage stop and charger status for the indicator. Only show charge complete when the USB, pack and charger state support it.

## Connector and signal map

| Interface | Contract |
|---|---|
| USB-C | Charge input, USB data for programming and test. Edge access with the shell supported against plug insertion forces. |
| Battery | Two pins, protected 1S pack, keyed and polarized. Confirm the actual pack before assigning pins. |
| Lower and upper servo | Two three-pin ports, each with signal, switched VBAT, and ground. Match the existing PTK harness order on the samples. |
| Slide switch and status | One enclosure-accessible ON/OFF switch and one red/green or RGB indicator visible after assembly. |
| Internal control | Two independent PWM outputs, IMU bus and optional interrupt, switch and VBUS sense, default-off motor enable, two charger-status inputs, and a battery ADC input. |

## Cost and fabrication

Put all components on one side if the enclosure and assembly allow it. Start with Basic or Preferred parts where they meet electrical and mechanical requirements, and confirm exact availability and placement rules for the connectors, switch and IMU. Compare **complete quotes** at prototype quantity and at the quantity needed for 21 complete robots. Use the smallest separate prototype board order that allows bring-up and rework. Include PCB, parts, setup, stencil, X-ray or manual placements where applicable, freight and tax. JLCPCB's published Standard single-sided setup and stencil alone total **$33.77**, before assembly and inspection. [JLCPCB assembly pricing](https://jlcpcb.com/help/article/pcb-assembly-price)

The first KiCad pass can cover the MCU reference circuit, signals, USB data, test pads, charging and motor power. Use the calculated allowances to select provisional motor-path parts and copper. Confirm the final footprints against connector drawings before releasing the prototype, and get a complete assembly quote. Record power-state measurements and firmware timing on the validation unit before releasing the pilot. [Validation checklist](VALIDATION.md)
