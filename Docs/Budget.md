# Procurement estimate · 28 December 2026

Full budget **₹91,373.94 (US$976.53)** including delivery to 560059. With the 8 GB Pi 5 already owned the estimated cash needed is **₹74,423.94 (US$795.38)**.

- Compute · ₹20,698.04 (US$221.20)
- Motion · ₹27,306.46 (US$291.83)
- PCB · ₹22,291.04 (US$238.23)
- Electrical · ₹3,456.32 (US$36.94)
- Panel · ₹5,095.00 (US$54.45)
- Print · ₹6,321.08 (US$67.55)
- Delivery · ₹6,206.00 (US$66.32)

[All purchase units](../BOM.csv) include packs and spare boards. [Fitted quantities](../Electronics/Board-BOM.csv) cover one Bridge and four Matrix boards. Only the Pi is confirmed owned. The panel is included as an option and can be deferred. The rails alone account for ₹19,692. Confirm travel before committing that amount.

Listing means a public reference price. Allowance means a planning assumption even when a candidate link is supplied. The [exchange reference](https://valuta.exchange/usd-to-inr) is fixed here at ₹93.57 per USD. Divide aggregate rupees before rounding. Stock, tax treatment, import duties, minimum quantities and fit remain open. Labour, tools and printer depreciation are excluded. The totals assume self assembly.

## Bare boards and stencils

[WhyPCB](https://www.whypcb.com/) lists five 100 × 100 mm four-layer boards at ₹2,500. Scaling that batch by area gives these estimates for 1.6 mm FR4.

- Bridge · 151 × 83 mm × ₹0.25/mm² = ₹3,133.25 for five. Four spare.
- Matrix · 199.5 × 199.5 mm × ₹0.25/mm² ≈ ₹9,950.06 for five. One spare.
- Two stencils at the published 300 × 200 mm reference size add ₹4,000. Matrix leaves virtually no edge margin. Allow another ₹500 if it needs the 380 × 280 size.

This linear model ignores panel yield and setup differences. It is not a manufacturer quotation. No files were uploaded. Confirm stackup, via capabilities, finish and stencil borders before release.

## Printing

[Mesh breakdown](Print.csv) covers 132 parts across 37 STLs. For each part take the smaller of solid volume and surface area times 1.2 mm as shell volume. Add 20% of the remaining volume then multiply by 1.24 g/cm³ for PLA and by quantity. The result is 3,189.94 g against 4,479.95 g solid. Adding 15% for supports and waste gives 3,668.43 g. Allow roughly 188 g white for half the pieces and 32 squares with waste and the rest black. Buy four black rolls and one white at ₹1,299 and ₹949 respectively per kg. Consumption costs about ₹4,700 within the ₹6,145 roll purchase.

At an assumed 20 g/h and 120 W average the printer uses about 22 kWh over 183.4 hours. At ₹8/kWh that adds ₹176.08. These are planning figures pending slicer weights, joint design and actual energy use. Printer hours do not count toward the journal.

## Delivery to 560059

Allow ₹99 per domestic storefront across 44 domains after combining Ktron and excluding the owned board, PCB vendor and Mouser. The [PartsBaba listing](https://partsbaba.com/products/10-pin-jst-ph-2-0mm-one-side-female-30cm) provides a small-order benchmark. Add ₹250 for boards, ₹400 for oversize parcels and ₹1,200 for import freight. Consolidating orders may lower this. No PIN-specific checkout rate was obtained. Replace allowances with landed prices before funding.
