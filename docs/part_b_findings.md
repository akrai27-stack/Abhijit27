# Where to look first

Among 24 cells with at least 150 orders, Mumbai's Andheri evenings recorded 8.2627% on time. In Bengaluru, Koramangala evenings recorded 30.5785% and Whitefield lunch 51.4986%. Together they cover 1323 orders. Fourth was Powai evening at 70.1717%. Its gaps in percentage points were 70.1717 − 8.2627 = 61.9090, 70.1717 − 30.5785 = 39.5932 and 70.1717 − 51.4986 = 18.6731.

Evening was the weakest band (54.2256%), Fruits & Vegetables the weakest category (62.8239%) and Andheri the weakest cluster (64.9351%). Staffing from the Andheri average would conceal the severity of the evening failure. An evening-only response would also miss Whitefield lunch.

Counting exactly ten minutes gives 77.9025% under ≤10 versus 65.0905% under <10. That difference of 77.9025 − 65.0905 = 12.8120 percentage points changes the reported performance without changing a single delivery.

## One-sided Welch tests on minutes, alpha = 0.05

For the first test, H0 says mean time elsewhere ≥ mean time in the selected cells. H1 says elsewhere is faster. The means were 8.1374 and 12.0907 minutes. Reject H0 (p displayed as 0.0000 after rounding). A Type I error would shift resources to a supposed delay that does not persist in the population. Selecting the worst cells on related outcomes in the same sample exaggerates the evidence. Retest these fixed cells on fresh orders.

For the control, H0 says Thane's mean ≥ Powai's mean and H1 says Thane's mean is lower. At 8.2602 versus 8.3104 minutes, p = 0.2697. Fail to reject H0. Sampling variation could hide a real advantage, so equality remains unproven. A Type II error would miss a genuinely faster Thane process worth investigating.

These comparisons locate delays. Unmeasured queues at the dispatch counter could produce the same pattern without any shortage of riders. Cause unknown.

Sources are outputs/part_a_results.txt, outputs/part_b_results.txt and outputs/part_b_cell_table.csv.
