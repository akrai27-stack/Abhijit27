# Shift review audit

Both runs used the same question in separate signed-out ChatGPT conversations. Only the second received the specification and aggregate evidence. The figures below compare the response at its displayed precision with the original four-decimal results.

| Guided claim | Checked against | Verdict |
|---|---|---|
| 77.90% within ten minutes | outputs/part_a_results.txt, on_time_pct = 77.9025% | supported |
| Under ten minutes represents a separate group implied by “Another 65.09%” | outputs/part_a_results.txt, on_time_pct_strict = 65.0905% is included in 77.9025% | contradicted |
| Andheri evening 8.26% | outputs/part_b_results.txt, bottleneck_1_on_time_pct = 8.2627% | supported |
| Koramangala evening 30.58% | outputs/part_b_results.txt, bottleneck_2_on_time_pct = 30.5785% | supported |
| Whitefield lunch 51.50% | outputs/part_b_results.txt, bottleneck_3_on_time_pct = 51.4986% | supported |
| 1,323 orders across the three cells | outputs/part_b_results.txt, bottleneck_orders = 1323 | supported |
| 12.09 minutes versus 8.14 elsewhere | outputs/part_b_results.txt, test1_mean_b = 12.0907 and test1_mean_a = 8.1374 | supported |
| Shorter distance saves an estimated 9,028.50 minutes | outputs/part_c_results.txt, fix_rank_1_minutes_saved = 9028.5037 | supported |
| Evening capacity saves an estimated 7,017.75 minutes | outputs/part_c_results.txt, fix_rank_2_minutes_saved = 7017.7456 | supported |
| Produce picking saves an estimated 2,960.51 minutes | outputs/part_c_results.txt, fix_rank_3_minutes_saved = 2960.5123 | supported |

## Corrections before an operating review

The baseline directs managers to Santacruz West and four other Mumbai localities absent from outputs/part_b_cluster_table.csv. The sample instead identifies Andheri evening as the weakest cell. The baseline also attributes Mumbai delays to labour shortages. The regression in outputs/part_c_regression.csv does not measure packer shortages or establish that cause. Record queue times during the pilot to test that idea.

The guided response's word “Another” risks double counting. The strict group is a subset of all on-time deliveries. The difference of 77.9025% − 65.0905% = 12.8120 percentage points represents orders delivered at exactly ten minutes. The guided reply also exceeded the requested limit of under 160 words.

## Comparison

The baseline used public reporting to propose a city-wide diagnosis outside the sample. The evidence pack narrowed the decision to specific shifts and ranked the three trials by estimated minutes. Neither reply establishes the cause of Andheri’s residual delay or guarantees the benefit of extra cover.
