# Order extract

One intended row per order. Defect counts come from outputs/part_a_results.txt. Ownership is proposed.

|Table|Column|Meaning|Unit or values|Owner|Quality risk|
|---|---|---|---|---|---|
|orders_raw|order_id|Order reference|Integer ID|Order platform|60 exact duplicate rows repeat orders and overweight their outcomes.|
|orders_raw|store_id|Fulfilling dark store|Integer ID|Store master data|Numeric distance between IDs has no geographical meaning.|
|orders_raw|cluster|Store area|Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout|Network planning|17 spellings split 6 areas through aliases, spaces and case.|
|orders_raw|city|Service market|Mumbai or Bengaluru|Regional operations|A wrong cluster mapping moves failures between markets.|
|orders_raw|category|Order group|Fruits & Vegetables, Dairy & Bread, Snacks & Beverages, Household, Personal Care|Merchandising|10 spellings for 5 groups can undercount produce.|
|orders_raw|order_ts|Placement time|YYYY-MM-DD HH:MM:SS|Order platform|A timezone shift assigns orders to the wrong shift.|
|orders_raw|items|Basket size|Items per order|Picking team|Item counts can conceal differences in handling effort.|
|orders_raw|distance_km|Store to customer distance|km|Routing|42 values exceed 10 km and could distort the distance slope.|
|orders_raw|riders_per_open_order|Online riders divided by open orders at placement|Riders per open order|Workforce planning|Rising demand lowers the ratio even with unchanged staffing.|
|orders_raw|delivery_min|Placement to delivery|Minutes|Last mile|266 blanks and 23 values above 90 minutes affect both the denominator and the estimated delay.|
