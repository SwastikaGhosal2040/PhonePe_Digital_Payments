# PhonePe Digital Payments: Insights

PhonePe payments grew from ₹1.6 lakh crore in 2018 to ₹155.4 lakh crore in 2025. Growth is now slowing, everyday merchant payments drive it, and the North-East and island territories have the biggest shortage of merchants.

Data: PhonePe Pulse, 2018 Q1 to 2026 Q2, 36 states and union territories. ₹1 lakh crore = ₹10¹².

## Growth

![Quarterly value, count and average transaction value](images/growth_trend.png)

- **Value grew 92% a year** on average from 2018 to 2025, and transaction count grew 97%. Both start from a very small base.
- **Growth is slowing:** value rose 50% in 2023, 37% in 2024 and 20% in 2025.
- **Payments are getting smaller:** the average fell from ₹1,827 in 2020 to ₹1,209 in 2025.

## Payment mix

![Share of transactions by type](images/payment_mix.png)

- **Merchant (Retail) payments** rose from 49% of transactions in 2018 to 62% in 2025.
- **Person-to-person payments** fell from 47% to 32%.
- **Utility payments** peaked at 15% in 2021 and are now about 6%.

## Geography

![Transaction value by state, 2025](images/choropleth_value_2025.png)

- **Five states hold 53% of 2025 value:** Maharashtra, Karnataka, Telangana, Andhra Pradesh and Uttar Pradesh.
- **Bengaluru Urban leads all districts** with ₹7.9 lakh crore, more than twice Pune's ₹3.6 lakh crore. The top 10 of 783 districts hold 18% of value.
- **The North-East is growing fastest:** Meghalaya grew 43%, Manipur 40% and Assam 31% in 2025. Rajasthan was slowest at 13%.

![Value growth by state, 2024 to 2025](images/choropleth_growth_2025.png)

### Average transaction value by state

The national average was ₹1,209 per transaction in 2025.

| Highest | ₹ | Lowest | ₹ |
|---|---|---|---|
| Manipur | 1,719 | Dadra and Nagar Haveli and Daman and Diu | 808 |
| Ladakh | 1,690 | Lakshadweep | 1,019 |
| Nagaland | 1,479 | Chandigarh | 1,044 |
| Andhra Pradesh | 1,451 | Assam | 1,052 |
| Mizoram | 1,396 | Uttarakhand | 1,062 |

- **Large states differ too:** among the five biggest by value, Andhra Pradesh (₹1,451) and Telangana (₹1,331) are above average, while Karnataka (₹1,167), Uttar Pradesh (₹1,160) and Maharashtra (₹1,082) are below it.
- **Payments are getting smaller everywhere:** the average fell in all 36 states and union territories in 2025, and all are below their 2020 level.

## Users and merchants

![Registered users per merchant](images/choropleth_users_per_merchant.png)

- PhonePe had about **712 million registered users and 51 million merchants** in Q2 2026, or 14 users per merchant.
- **The widest gaps** are in Ladakh (94 users per merchant), Lakshadweep (49), Sikkim (43), Andaman & Nicobar (38), Meghalaya (38) and Goa (37).
- **The smallest gaps** are in Delhi (11) and Uttar Pradesh (12).

## COVID-19 and seasonality

- Value slipped 2% in Q2 2020, during the lockdown, then jumped 48% in Q3. The timing fits a COVID-19 effect but does not prove one.
- **There is no clear seasonal peak.** Q4 holds 28.6% of annual value against 21.6% for Q1, but that is mostly growth during the year. Quarter-on-quarter growth does not differ significantly between quarters (p = 0.63).

## Recommendations

1. **Sign up merchants where the gap is widest:** Ladakh, Lakshadweep, Sikkim, Andaman & Nicobar, Meghalaya and Goa.
2. **Invest in the North-East** while it is growing fastest, for example with regional-language marketing and QR drives.
3. **Protect the large metro markets** such as Bengaluru, Pune and Hyderabad with better merchant tools.
4. **Build for small payments,** since the average payment is shrinking and the merchant share is rising.
5. **Plan capacity for steady growth through the year,** not only for a Q4 peak.

## Limits of the data

- Registered users and merchants are running totals, not active accounts.
- The figures cover PhonePe only, not all UPI payments.
- State value is not adjusted for population.
- 2026 covers only the first two quarters.

## Files

| File | What it is |
|---|---|
| `phonepe_analysis.ipynb` | Full analysis in two parts: business questions, then a 23-step EDA checklist |
| `app.py` | Streamlit dashboard with year, quarter, metric and state filters |
| `phonepe_data.py` | Data loading and cleaning, shared by the notebook and dashboard |
| `sql/` | Table definitions and analysis queries |
| `scripts/load_to_db.py` | Loads the CSVs into SQLite and runs the queries |
| `images/` | Charts and maps, plus `choropleth_slider.html`, an interactive map to open in a browser |
| `data/phonepe_cleaned.csv` | Cleaned district data with derived columns, made by the notebook |
| `data/india_states.geojson` | State boundaries for the maps, from a [public gist by jbrobst](https://gist.github.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112) |

## Run it

```
pip install -r requirements.txt
streamlit run app.py
python scripts/load_to_db.py --run
```
