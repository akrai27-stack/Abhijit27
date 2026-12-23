import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

def save(part, results):
    with open(f"outputs/part_{part}_results.txt", "w") as out:
        for key, value in results.items():
            print(key, "=", fmt(value), file=out)

def cluster(x):
    return {"andheri":"Andheri", "andheri w":"Andheri", "powai":"Powai",
            "thane":"Thane", "koramangala":"Koramangala", "kormangala":"Koramangala",
            "whitefield":"Whitefield", "white field":"Whitefield",
            "hsr":"HSR Layout", "hsr layout":"HSR Layout"}[x.strip().lower()]

def category(x):
    return x.strip().lower().replace(" and ", " & ").title()

def hour(ts):
    return int(ts[11:13])

def band(h):
    if h <= 10:
        return "Morning"
    if h <= 14:
        return "Lunch"
    if h <= 18:
        return "Afternoon"
    return "Evening"

def clean():
    raw = load_csv("data/orders_raw.csv")
    d = drop_exact_duplicates(raw).copy()
    r = dict(raw_rows=len(raw), duplicate_rows=len(raw)-len(d), rows_after_dedupe=len(d),
             blank_delivery_min=int(d.delivery_min.isna().sum()),
             impossible_delivery=int((d.delivery_min > 90).sum()),
             impossible_distance=int((d.distance_km > 10).sum()),
             distinct_cluster_spellings_before=count_distinct(d.cluster),
             distinct_category_spellings_before=count_distinct(d.category))
    d["cluster"] = d.cluster.map(cluster)
    d["category"] = d.category.map(category)
    r["distinct_cluster_after"] = count_distinct(d.cluster)
    r["distinct_category_after"] = count_distinct(d.category)
    time = d[d.delivery_min <= 90].delivery_min.median()
    km = d[d.distance_km <= 10].distance_km.median()
    r.update(median_valid_delivery=time, median_valid_distance=km)

    def correct_time(x):
        return time if x > 90 else x

    def correct_distance(x):
        return km if x > 10 else x

    d["delivery_min"] = d.delivery_min.map(correct_time)
    d["distance_km"] = d.distance_km.map(correct_distance)
    d = d.dropna().copy()
    d["order_date"] = pd.to_datetime(d.order_ts).dt.normalize()
    d["order_hour"] = d.order_ts.map(hour)
    d["band"] = d.order_hour.map(band)
    d["on_time"] = (d.delivery_min <= 10).map(int)
    d["on_time_strict"] = (d.delivery_min < 10).map(int)
    d["fruits_veg"] = (d.category == "Fruits & Vegetables").map(int)
    d["evening_peak"] = (d.band == "Evening").map(int)
    r.update(rows_clean=len(d), distinct_order_dates=count_distinct(d.order_date),
             orders_mumbai=len(d[d.city=="Mumbai"]), orders_bengaluru=len(d[d.city=="Bengaluru"]),
             on_time_pct=d.on_time.mean()*100, on_time_pct_strict=d.on_time_strict.mean()*100,
             mean_delivery_min=d.delivery_min.mean(), median_delivery_min=d.delivery_min.median(),
             fruits_veg_orders=int(d.fruits_veg.sum()), evening_peak_orders=int(d.evening_peak.sum()))
    return raw, d, r

if __name__ == "__main__":
    raw, d, results = clean()
    fingerprint = (f"orders_raw.csv rows = {len(raw)}\nsum of items = {int(raw['items'].sum())}\n"
                   f"sum of store_id = {int(raw.store_id.sum())}")
    print(fingerprint)
    with open("outputs/fingerprint.txt", "w") as out:
        print(fingerprint, file=out)
    save("a", results)
