# Digital Payments & Fraud Analytics
End-to-end portfolio project using Python (Pandas), SQL and Power BI to analyse digital payment activity, fraud patterns, payment success, merchant risk and customer indicators.

**Data notice:** All data is synthetic, created for learning and portfolio demonstration. The fraud label and risk score are simulated, not a production fraud model.

## Dataset
- 15,000 transactions; 2,500 customers; 250 merchants.
- Fraud-labelled rows: 299 (1.99%).
- Files: `data/transactions.csv`, `data/customers.csv`, `data/merchants.csv`.

## Run Python
```bash
pip install -r requirements.txt
python python/analyze_fraud.py
```
Open `notebooks/digital_payment_fraud_analysis.ipynb` in Jupyter for an interactive walkthrough.

## Power BI Desktop
1. Get Data → Text/CSV; import all three CSVs.
2. Create relationships from the DAX guide.
3. Add measures from `power_bi/DAX_measures_and_model.md`.
4. Use `dashboard_reference/` images as layout guides and create native Power BI visuals.
5. Save as `Digital_Payment_Fraud_Analytics.pbix`.

## SQL
Run queries from `sql/fraud_analysis_queries.sql` after importing CSVs into tables named transactions, customers and merchants. Queries use PostgreSQL-style syntax.

## Analysis questions
- What is the fraud rate and fraud value?
- Which payment methods/channels have higher observed fraud rates?
- How do merchant category and risk tier relate to fraud?
- How does fraud vary by KYC status, city, device and hour?
- How do payment value and fraud trends change month to month?
