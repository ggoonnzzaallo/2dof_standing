# Rev D pilot costs and sourcing

**20 sales, one validation build, 42 servos.** The same PTK 7465 MG was **$32.46 delivered per pair** in C3. The prior build cost **$79.63** in receipt-backed installed parts and an estimated **$82.63–85.63** in materials. [C3 BOM benchmark](../../BOM.md#historical-cost-benchmark)

## Sourcing status

- **Servos:** Quote requested from PTK for 42 standard non-waterproof PTK 7465 MG servos, with original horns and screws, shipping to California, lead time and an AliExpress ordering option. Supplier quote pending. The earlier AliExpress promotion applied to one pack, so its unit price is unsuitable as a batch assumption. [PTK Servo Store listing](https://www.aliexpress.us/item/3256807624827853.html)
- **PCB assembly:** **$16 landed per board** is a target. Quote fab, parts, assembly, inspection, tax and shipping as one package. Confirm that the tall and through-hole parts can be installed by the assembler before choosing the footprints. [JLCPCB pricing structure](https://jlcpcb.com/help/article/pcb-assembly-price)
- **Battery:** **$8 landed per pack** is a target, subject to connector, pulse load, fit and shipping documentation.
- **Printed parts, fasteners and retention hardware:** **$5 per sellable unit** is a target. Use the final slicer estimate and tally actual fastener and print-reject costs.

## Servo price checks

The Wing-Win Model Store AliExpress cart showed **42 PTK 7465 MG-D at $11.15 each**, **$1.97 shipping**, and a **$470.27 cart total**, or **$11.20 per servo** rounded. The selected option says **PTK 7465 MG-D** and the parent listing says **7465W MG Waterproof**. Confirm that the standard non-waterproof variant and original horns and screws are included. The cart is **$0.33 below the full batch cost ceiling** for 30% modeled margin at $99, before any tax or fees added at checkout. The manufacturer's spec starts at **5.0 V**. The existing pair operated on 1S, and replacement-batch performance at the low end of the charge remains unverified. [PTK standard specification](https://www.ptkhobby.com/en/sys-pd/234.html) · [PTK waterproof model](https://www.ptkhobby.com/sys-pd/193.html)

PTK's manufacturer storefront on Alibaba also advertises the 7465 family at about **$6 per servo before freight**, with a four-piece minimum shown. Confirm variant, hardware, 42-piece pricing and all delivered charges to California with the supplier. [Manufacturer storefront product](https://www.alibaba.com/product-detail/PTK-7465W-MG-9g-servo-Factory_1601582563633.html) · [Supplier's advertised unit price](https://www.alibaba.com/wholesale/rc-parts-accessories.html)

The AGFrc-Official Store AliExpress cart showed **20 individual B05CLS servos at $9.79 each**, **$13.97 shipping**, and an **estimated total of $209.77**. That is **$10.49 per servo with shipping shown**, or **$20.98 per robot**, before any tax or fees added at checkout. The cart used a Cyber Monday discount and covers ten robots. Pilot pricing and availability for 42 remain open. [AliExpress listing](https://www.aliexpress.com/item/1005001867780985.html)

At the same per-servo cost, 42 would extrapolate to **$440.52**, with **31.5% modeled margin at $99** before any extra tax, mount or harness costs. The cart price is **$1.49 per servo above the $9 landed target**. Keep the B05CLS as a sample candidate until its actual 42-unit delivered cost can be compared with the PTK quote and its loaded travel and self-righting performance are verified. [Smaller servo requirements](README.md#smaller-arm-options)

## Battery candidates

The C3 E-flite 500 mAh pack cost **$14.49 delivered** per installed unit. Horizon lists it at **$9.99** before shipping and tax. Dreamworks lists the same SKU at **$5.99** with three in stock when checked, useful for samples. Neither listing establishes the pilot's landed price. [Horizon listing](https://www.horizonhobby.com/product/1s-3.7v-500mah-25c-li-po-battery-jst-rcy/EFLB5001S25.html) · [Dreamworks clearance](https://dreamworksrc.com/product/1s-3-7v-500mah-25c-li-po-battery/)

The first cost-down sample candidate is the **Turnigy BoltX 1S 450 mAh LiHV with BT2.0**, SKU `9067160030`. HobbyKing lists the ten-pack `5x9067160030` at **$18.35** (about **$1.84 per cell**) before shipping and tax. California delivery cost and pilot stock are open. The supplier's **60 × 18 × 8 mm** envelope clears the existing Rev D CAD as a box, with **2.4 mm** to the lid. Check dimensional variation, the actual plug and lead fit, and remaining runtime at the intended **4.20 V** charge ceiling. HobbyKing lists standard LiPo charger compatibility, so use 4.20 V for the evaluation and measure usable capacity at our cutoff. The 500 mAh BoltX model is **67 mm** long and exceeds the cup's **63.6 mm** nominal internal width. [HobbyKing multi-pack pricing](https://hobbyking.com/all-products.html) · [450 mAh specs](https://hobbyking.com/de_de/450mah-1s-bt-2-0-70c-lihv-pack-of-2.html?stock_id=5) · [500 mAh specs](https://hobbyking.com/500-1s-bt-2-0-70c-lihv-pack-of-2.html)

The 450 mAh sample requires a BT2.0 mating connector. The JLCPCB catalog option was out of stock when checked. Get an assembler quote or approved alternative before freezing the connector. Confirm the exact pack's protection and UN 38.3 test summary, then validate sag at **2.1 A** heavy load and **3.1 A** short bursts. The retail listing does not document pack protection. A production decision requires a verified protected pack or a separately designed and validated hardware protection circuit. Keep **$8 landed** in the baseline while evaluating **$5 landed** as a cost-down scenario. That saves **$63 across 21 packs** and adds about **3.0 percentage points** to per-sale margin at $99, with other costs held constant. [Assembler listing](https://jlcpcb.com/partdetail/JLCPCBAssembly-BT20/C9900257156) · [Validation checklist](VALIDATION.md)

### Packs for the 54 × 58 mm enclosure

- **HobbyKing 300 mAh BT2.0:** The 44 × 17 × 7 mm Turnigy BoltX `9067160025` fits the body allowance. The US warehouse listing showed **$13.75 for 10** and **$2.99 for two**, or **$30.49 for 22** before freight and tax at those prices. Pilot order quantity and delivered cost are unverified. [Ten-pack and pricing](https://hobbyking.com/fr_fr/turnigy-boltx-lihv-1s-300mah-3-8v-80c-lipo-battery-pack-w-bt2-0-for-whoop-micro-drone-10-pack.html?stock_id=5) · [Dimensions](https://hobbyking.com/turnigy-boltx-lihv-1s-300mah-3-8v-80c-lipo-battery-pack-w-bt2-0-for-whoop-micro-drone-10-pack.html)
- **AliExpress 400 mAh 802035 drone pack:** A recorded listing price was **$7.92 for the advertised five-pack**, or **$39.60 for 25** if that price and variant apply. Live US price, pack quantity, shipping and seller specs remain unverified. Comparable retailer stock is described as approximately **37 × 20 × 8 mm**. Confirm the exact pack's dimensions, connector and polarity, discharge performance near cutoff, protection and transport test summary before ordering production quantity. [AliExpress listing](https://www.aliexpress.com/item/32916630348.html) · [Archived price](https://cs.pricearchive.org/aliexpress.com/item/32916630348) · [802035 size example](https://batteryint.com/products/3-7v-400mah-lipo-battery-for-h107-h31-ky101-e33c-e33-u816a-v252-h6c-rc-drone-spare-parts-802035-battery-charger-set)

## Margin model

Targets per sellable unit are **$29 for non-servo materials**, **$3 for packaging**, **$7.50 for 15 minutes of assembly and test at $30/hour**, and **$3 for rework and replacements**. That makes the **non-servo cost $42.50** per sellable unit. The table charges the entire 42-servo order to the 20 sales, including the pair used for validation.

| Landed price per servo | Total for 42 | Production cost allocated per sale | Margin at $89 | Margin at $99 |
|---|---:|---:|---:|---:|
| $8.00 | $336.00 | $59.30 | 30.0% | 36.8% |
| $9.00 | $378.00 | $61.40 | 27.7% | 34.7% |
| $10.00 | $420.00 | $63.50 | 25.3% | 32.6% |

Payment fees are modeled at **3% + $0.30** and shipping to the customer is assumed to be paid separately. Per-sale margin equals (price minus payment fee minus allocated production cost) divided by price. The remaining validation-unit parts and labor, PCB prototypes, tools and any compliance costs are separate. Add their actual totals divided by 20 to see the full pilot economics.

At **$99**, the 30% floor leaves **$470.60** for the full landed servo order, or **$11.20 per servo rounded down to cents**, given the other targets. At **$89**, it leaves **$336.60**, or **$8.01 per servo rounded down**. The sourcing target is **$9 delivered** and the working retail scenario is **$99**. Recalculate before committing to a sale price or buying in quantity.
