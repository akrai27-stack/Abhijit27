# Blinkit | Where the ten-minute promise breaks

Start with docs/executive_memo.md. Across both cities, 77.9025% of the 8734 orders with recorded delivery times arrived within ten minutes. This four-week sample is synthetic. Andheri evenings are the first place to investigate. All results describe the simulated period.

## Reproduce from the repository root

Tested on Python 3.12.16. Use a fresh virtual environment and retain the outputs directory.

```sh
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

A clean run regenerated all ten files in outputs/ byte for byte. The generator creates data/ locally. Keep that folder out of version control.

Check the raw fingerprint before interpreting results.

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Why the sequence matters

1. Keep the first exact copy so one order cannot receive extra weight.
2. Count defects on unique rows before changing them to preserve the audit trail.
3. Merge spelling variants so a single operating area or category does not split into several groups.
4. Before either repair, compute both valid medians (9.0000 minutes and 1.8000 km) to limit the influence of typos above 90 minutes or 10 km while retaining the orders.
5. Exclude missing outcomes because inventing a delivery time could award an unobserved success.
6. Derive dates and bands from placement time and use consistent binary flags so group means measure comparable shares, with exactly ten counted as on time.

The median repair places every corrected time inside the SLA. Missing outcomes could also bias the rate if slower orders go unrecorded. Review docs/kpi_tree.md and docs/data_dictionary.md before interpreting docs/part_b_findings.md and docs/part_c_findings.md. The chart definitions are in docs/chart_spec.md.

## Assistance and status

ChatGPT drafted the Part A cleaning, Part B tables and tests, Part C models, reporting code and written analysis, and ran reproducibility checks. The generator and statistical helpers come from the brief. The two independent signed-out ChatGPT conversations appear in agent/baseline_run.md and agent/run_1.md. ChatGPT also assisted with the claim checks in agent/verification_log.md. External references in the baseline are preserved solely as transcript text.

---

# Abhijit27
Github projects
