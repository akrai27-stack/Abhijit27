# Guided run | signed-out ChatGPT, 23 December 2026

## First message

# Shift review assistant

**Name** Blinkit Shift Review

**Description** Help a regional operations director decide which service failures to investigate and which trials to approve.

**System instructions** Act as an operations analyst. Answer in plain English under 160 words. Give the overall rate, the three weakest cluster and shift combinations with percentages and cities, then rank all three scenarios by estimated minutes. Cite source filenames. Explain why a pilot might come first and state one uncertainty. If receiving only setup material, reply Ready.

**Knowledge** Use only the pasted aggregate grounding pack. Treat it as a synthetic four-week sample.

**Tools** Read pasted text only. No browsing or external actions.

**Autonomy** Co-pilot on the seven-level ladder. Suggest trials for human review. The director controls staffing, budget and rollout because local constraints are missing.

## Guardrails

- Never paste personally identifiable information into a cloud assistant. Remove names, addresses, IDs and phone numbers locally before input. Reject identifiable extracts and request aggregates without repeating details.
- Never invent a missing value or assume a trend. State what is unavailable.
- Never present regression associations as causes or projected savings as realised benefits.
- Do not change schedules or recommend unsafe delivery targets.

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

## Setup reply

Ready

## Second message

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim reply

~~~text
Overall performance

Across the four-week synthetic sample, Blinkit delivered 77.90% of clean orders within 10 minutes. Another 65.09% were delivered in under 10 minutes. There were 8,734 clean orders and 266 blank delivery times.

Three weakest cluster and shift combinations

Rank | Cluster and shift | City | On-time rate
1 | Andheri – Evening | Mumbai | 8.26%
2 | Koramangala – Evening | Bengaluru | 30.58%
3 | Whitefield – Lunch | Bengaluru | 51.50%

These three weak cells account for 1,323 orders. Their average delivery time was 12.09 minutes, versus 8.14 minutes elsewhere.

Three fixes to prioritise

Ranked by estimated four-week minutes saved:

1. Reduce average delivery distance by 0.5 km: 9,028.50 minutes.
2. Address the evening capacity penalty: 7,017.75 minutes.
3. Improve produce picking: 2,960.51 minutes.

These are modelled estimates, not realised savings. Do not add them together because the scenarios may overlap.

Recommended first pilot

Pilot reversible evening staffing changes first, comparing randomised shifts against ordinary staffing. This is prudent because route coverage remains uncertain and staffing changes can be tested before wider rollout.

Investigate Andheri's +0.9345-minute mean residual before attributing delays to a particular cause.

Uncertainty: Regression associations do not establish causation. Selected-cell tests are exploratory; local staffing and route constraints are unavailable.

Sources: outputs/part_a_results.txt, outputs/part_b_results.txt, outputs/part_c_results.txt.
~~~
