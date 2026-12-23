# Regional operating review

## Which shifts miss the promise most often?

Use horizontal bars to compare the four lowest qualifying cells. The vertical axis names the cluster and band. The horizontal axis shows on-time percentage from zero to 100. A truncated baseline would exaggerate the gaps. Use blue for Mumbai and orange for Bengaluru with direct city labels. Show order counts alongside bars. Source is outputs/part_b_cell_table.csv.

|Cell|Orders|On time (%)|
|---|---:|---:|
|Andheri evening|472|8.2627|
|Koramangala evening|484|30.5785|
|Whitefield lunch|367|51.4986|
|Powai evening|466|70.1717|

## Which clusters take longer than predicted?

Diverging horizontal bars compare actual minus predicted minutes on the horizontal axis by cluster on the vertical axis. Centre a symmetric scale at zero so direction and length remain interpretable. Use orange for positive and blue for negative values, with signed labels and a dashed +0.5 flag line. Source is outputs/part_c_residual_by_cluster.csv.

|Cluster|Mean residual (minutes)|
|---|---:|
|Andheri|+0.9345|
|Koramangala|+0.3145|
|Whitefield|+0.1895|
|Powai|−0.4657|
|HSR Layout|−0.4916|
|Thane|−0.4986|

## Which change has the largest modelled opportunity?

Horizontal bars compare scenarios on the vertical axis by estimated network minutes saved over four weeks on the horizontal axis. Start at zero to preserve ratios. Use increasing blue saturation for larger savings and label each bar. Source is outputs/part_c_results.txt.

|Scenario|Minutes|
|---|---:|
|Shorter radius by 0.5 km|9028.5037|
|Evening capacity|7017.7456|
|Produce picking|2960.5123|

## Dashboard

Tile the shift and residual charts side by side above a full-width scenario chart. Give readers a city selector for the upper tiles, keeping the four original cells fixed. Selecting a shift filters the residual chart to its cluster across all hours. Keep the bottom tile labelled “Both cities, all orders” and independent of filters because the estimates apply to the whole network. Use colour-blind-friendly blue and orange with text labels. Avoid broken scales and decorative area effects that could push the lie factor above one.
