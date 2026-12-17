# Power BI Model & DAX
## Relationships
- customers[customer_id] 1:* transactions[customer_id]
- merchants[merchant_id] 1:* transactions[merchant_id]
Single direction from dimensions to transactions.
## Measures
```DAX
Total Transactions = COUNTROWS(transactions)
Total Payment Value = SUM(transactions[amount_inr])
Fraud Transactions = CALCULATE([Total Transactions], transactions[is_fraud] = 1)
Fraud Rate % = DIVIDE([Fraud Transactions], [Total Transactions], 0)
Fraud Value = CALCULATE([Total Payment Value], transactions[is_fraud] = 1)
Average Transaction Value = DIVIDE([Total Payment Value], [Total Transactions], 0)
Approved Transactions = CALCULATE([Total Transactions], transactions[transaction_status] = "Approved")
Approval Rate % = DIVIDE([Approved Transactions], [Total Transactions], 0)
Declined Transactions = CALCULATE([Total Transactions], transactions[transaction_status] = "Declined")
High Risk Transactions = CALCULATE([Total Transactions], transactions[fraud_risk_score] >= 80)
Fraud Loss Share % = DIVIDE([Fraud Value], [Total Payment Value], 0)
```
Format INR measures as ₹ currency and rate measures as percentages.
## Four report pages
1. Executive Overview: KPI cards, monthly payment value, fraud trend, payment mix.
2. Fraud Deep Dive: fraud rate by method, channel, merchant category and risk tier.
3. Customer & Merchant Risk: KYC status, customer city, merchant tier and high-risk profiles.
4. Payment Operations: approval/decline rate, device mix, hourly transaction activity and status.
