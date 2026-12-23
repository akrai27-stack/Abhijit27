# What counts as a successful delivery?

All figures use outputs/part_a_results.txt. Owners are proposed operating roles.

|Branch|Metric and current value|Owner|How to use it|
|---|---|---|---|
|North Star|100 × mean(on_time) = 77.9025% at ≤10 minutes|Regional operations|Measure the share of customers receiving the promise.|
|Driver|mean(delivery_min) = 8.7362 minutes|Dispatch|Reducing waits near the cutoff can move orders into compliance even when the overall mean looks healthy.|
|Driver|Evening share = 2757 / 8734 = 31.57%|Workforce planning|More demand in the weakest band pulls down the rate unless staffing keeps pace.|
|Driver|Produce share = 1891 / 8734 = 21.65%|Fresh operations|A heavier produce mix exposes more orders to the slowest category, so plan picking coverage accordingly.|
|Guardrail|100 × mean(on_time_strict) = 65.0905%|Last mile|Moving effort from early orders to borderline deliveries can leave more customers waiting exactly ten minutes.|
|Guardrail|median(delivery_min) = 9.0000 minutes|Store operations|Prioritising near-late orders can lengthen the typical customer's wait.|
|Guardrail|Blank share = 266 / 9000 = 2.96%|Delivery systems|Skipping late completion scans can inflate reported success while increasing missing outcomes.|

The tree is descriptive. Part C estimates adjusted relationships and sizes possible actions under assumptions that need testing.
