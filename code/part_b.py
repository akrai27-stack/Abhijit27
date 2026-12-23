import sys
sys.path.insert(0, ".")
import pandas as pd
from part_a import clean, save
from helpers import welch_test

def summarize(d, key):
    g = d.groupby(key)
    t = pd.DataFrame({"orders":g["order_id"].count(), "on_time_pct":g["on_time"].mean()*100,
                      "mean_delivery_min":g["delivery_min"].mean()})
    if key == "cell":
        t = t[t.orders >= 150]
    t = t.sort_values(by="on_time_pct")
    t.to_csv(f"outputs/part_b_{key}_table.csv", index_label=key, float_format="%.4f")
    return t

def test(r, name, a, b):
    values = welch_test(a, b)
    for label, value in zip(["mean_a","mean_b","t","df","p_one_tail"], values):
        r[name+"_"+label] = value
    r[name+"_reject_h0"] = values[-1] < 0.05

if __name__ == "__main__":
    _, d, _ = clean()
    d["cell"] = d.cluster + " | " + d.band
    cells = summarize(d, "cell")
    r = dict(cells_with_150_or_more=len(cells))
    for i in range(3):
        key = f"bottleneck_{i+1}"
        r[key] = cells.index[i]
        r[key+"_on_time_pct"] = cells.on_time_pct.iloc[i]
    r["fourth_lowest_cell"] = cells.index[3]
    r["fourth_lowest_on_time_pct"] = cells.on_time_pct.iloc[3]
    for key in ["band","category","cluster"]:
        t = summarize(d, key)
        r["lowest_"+key] = t.index[0]
        r["lowest_"+key+"_on_time_pct"] = t.on_time_pct.iloc[0]
    slow = (d.cell == cells.index[0]) | (d.cell == cells.index[1]) | (d.cell == cells.index[2])
    r["bottleneck_orders"] = int(slow.sum())
    test(r, "test1", d[~slow].delivery_min, d[slow].delivery_min)
    test(r, "test2", d[d.cluster=="Thane"].delivery_min, d[d.cluster=="Powai"].delivery_min)
    save("b", r)
