# Data Dictionary
All data is synthetic for learning and portfolio use; it is not real payment/customer data.
- `transactions.csv`: one row per transaction; includes amount, timestamp, payment method, channel, status, fraud label and simulated risk score.
- `customers.csv`: customer profile, tenure, city, KYC status and segment.
- `merchants.csv`: merchant category, city and simulated risk tier.
- `is_fraud`: 1 = synthetic fraud label, 0 = non-fraud.
- `fraud_risk_score`: simulated 1–99 score, not a trained or production model.
