# Four-week evidence

- outputs/part_a_results.txt records 8734 clean orders, 266 blank delivery times, 77.9025% delivered in ≤10 minutes and 65.0905% in <10 minutes.
- outputs/part_b_results.txt ranks Andheri evening (Mumbai) at 8.2627%, Koramangala evening (Bengaluru) at 30.5785% and Whitefield lunch (Bengaluru) at 51.4986%. City mapping follows the raw order extract. Fourth is Powai evening at 70.1717%.
- outputs/part_b_results.txt gives 1323 orders across the worst cells. The rest averaged 8.1374 minutes versus 12.0907 there. The one-sided Welch p rounds to 0.0000. Thane versus Powai gives p = 0.2697.
- outputs/part_c_results.txt gives estimated minutes saved over four weeks for reducing mean distance by 0.5 km (9028.5037), eliminating the evening penalty through capacity (7017.7456) and improving produce picking (2960.5123). Andheri's mean residual is +0.9345 minutes.

## Decision rules

1. Rank cells by ascending on-time percentage with at least 150 orders.
2. Reject the one-sided null only below 0.05. Treat selected-cell tests as exploratory.
3. Rank scenarios by descending minutes. Never add overlapping estimates.
4. Pilot reversible evening staffing first if route coverage is uncertain. Compare randomised shifts against ordinary staffing.
5. Investigate residuals above +0.5 minutes before attributing a delay to a cause.
