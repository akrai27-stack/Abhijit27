import sys
sys.path.insert(0, ".")
from helpers import ols_report
from part_a import clean, save

def analyze(d):
    terms = ["items", "distance_km", "evening_peak", "fruits_veg"]
    predictors = terms + ["riders_per_open_order"]
    corr = d[predictors].corr()
    full, full_r2, _ = ols_report(d[predictors], d.delivery_min)
    table, r2, n = ols_report(d[terms], d.delivery_min)
    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    r = dict(corr_riders_evening_peak=corr.loc["riders_per_open_order","evening_peak"],
             corr_items_distance=corr.loc["items","distance_km"], full_model_r2=full_r2,
             full_model_coef_evening_peak=full.loc["evening_peak","coef"],
             full_model_coef_riders=full.loc["riders_per_open_order","coef"],
             model_n=n, model_r2=r2)
    c = table["coef"]
    for term in ["intercept"] + terms:
        r["coef_"+term] = c[term]
        r["p_"+term] = table.loc[term,"p_value"]
    savings = dict(evening_peak_capacity=c["evening_peak"]*d.evening_peak.sum(),
                   fruits_veg_picking=c["fruits_veg"]*d.fruits_veg.sum(),
                   shorter_radius_0_5km=c["distance_km"]*0.5*n)
    for i, name in enumerate(sorted(savings, key=savings.get, reverse=True), 1):
        r[f"fix_rank_{i}"] = name
        r[f"fix_rank_{i}_minutes_saved"] = savings[name]

    def predict(row):
        return c["intercept"] + sum(c[x]*row[x] for x in terms)

    d["prediction"] = d.apply(predict, axis=1)
    d["residual"] = d.delivery_min - d.prediction
    t = d.groupby("cluster")[["residual"]].mean().sort_values(by="residual", ascending=False)
    t.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")
    r["clusters_flagged_residual_gt_0_5"] = "; ".join(sorted(t[t.residual > 0.5].index)) or "none"
    r["top_residual_cluster"] = t.index[0]
    r["top_residual_cluster_mean"] = t.residual.iloc[0]
    save("c", r)

if __name__ == "__main__":
    _, orders, _ = clean()
    analyze(orders)
