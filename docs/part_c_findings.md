# Pilot evening capacity first

The scenarios below use the full-precision coefficients in code/part_c.py. They measure potential minutes over four weeks. None estimates how many orders would cross the SLA threshold.

|Pilot order|Action and evidence|Model rank|Minutes saved if the assumption holds|
|---|---|---|---:|
|First|Add evening riders in Andheri and Koramangala, where only 8.2627% and 30.5785% meet the SLA. The network estimate assumes the entire 2.5454-minute adjusted evening penalty disappears across 2757 orders.|Second|7017.7456|
|Second|Route to a nearer stocked store where feasible. Check Whitefield lunch (51.4986%) for rerouting opportunities. The 2.0674 minutes per km slope assumes average distance can fall 0.5 km across 8734 orders.|First|9028.5037|
|Third|Stage produce and simplify quality checks without relaxing standards. Fruits & Vegetables records 62.8239% on time. The scenario removes the 1.5656-minute category difference across 1891 orders.|Third|2960.5123|

The capacity pilot is reversible and targets both worst shifts. Distance leads on paper, but overlapping stock and capacity are unverified. Dropping distant customers would change the denominator. Whitefield needs a separate lunch investigation before any routing change. The scenarios overlap and should not be added.

## What the model can explain

Rider availability and evening demand correlate at −0.9607, well beyond the absolute 0.70 warning threshold. Items and distance correlate at −0.0158. In the full model the positive rider coefficient (+0.2662) appears to imply that extra riders slow deliveries. The ratio moves with open orders and shares most of its variation with the evening flag, inflating uncertainty around their separate effects. Cutting riders on that basis would be unjustified.

Removing the ratio changes the evening coefficient from 2.7852 to 2.5454 minutes and R² from 0.6792 to 0.6790. The simpler model retains nearly the same fit. Only Andheri exceeds the +0.5-minute residual threshold. Actual times average 0.9345 minutes above predictions. Record pick completion and rider handoff times to locate the missing wait. Cause unknown.

## Randomised test

Within each target cluster, match comparable evening shifts by weekday and randomise entire rider-pool evenings to normal staffing or a planned extra rider allocation. Keep pools separate to limit spillover. Freeze eligibility, sample size and stopping date before launch using historical shift variation and the minimum worthwhile improvement.

Compare the mean shift share delivered in ≤10 minutes by assigned arm, using a one-sided randomisation test within matched pairs. H0 is test rate ≤ control rate. H1 is test rate > control rate. Use alpha = 0.05. Track cost per order, safety incidents, cancellations, missing scans and the strict rate before expanding. Traffic could explain the evening association, so added riders may save less than estimated.

Sources are outputs/part_b_results.txt, outputs/part_a_results.txt, outputs/part_c_results.txt and outputs/part_c_residual_by_cluster.csv.
