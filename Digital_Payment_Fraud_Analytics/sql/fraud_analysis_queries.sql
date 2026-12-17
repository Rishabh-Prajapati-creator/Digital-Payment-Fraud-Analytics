-- PostgreSQL-style analysis queries. Import the three CSVs as tables.
-- Overall KPIs
SELECT COUNT(*) total_transactions, SUM(amount_inr) payment_value_inr, SUM(is_fraud) fraud_transactions, ROUND(100.0*SUM(is_fraud)/NULLIF(COUNT(*),0),2) fraud_rate_pct, SUM(CASE WHEN is_fraud=1 THEN amount_inr ELSE 0 END) fraud_value_inr FROM transactions;
-- Monthly trend
SELECT DATE_TRUNC('month',transaction_timestamp::timestamp) month, COUNT(*) transactions, SUM(amount_inr) payment_value_inr, SUM(is_fraud) fraud_transactions, ROUND(100.0*SUM(is_fraud)/NULLIF(COUNT(*),0),2) fraud_rate_pct FROM transactions GROUP BY 1 ORDER BY 1;
-- Payment method
SELECT payment_method,COUNT(*) transactions,SUM(is_fraud) fraud_transactions,ROUND(100.0*SUM(is_fraud)/NULLIF(COUNT(*),0),2) fraud_rate_pct FROM transactions GROUP BY 1 ORDER BY 4 DESC;
-- Merchant category
SELECT m.category,COUNT(*) transactions,SUM(t.is_fraud) fraud_transactions,ROUND(100.0*SUM(t.is_fraud)/NULLIF(COUNT(*),0),2) fraud_rate_pct FROM transactions t JOIN merchants m USING(merchant_id) GROUP BY 1 ORDER BY 4 DESC;
-- Customer risk review
SELECT c.customer_id,c.city,c.kyc_status,COUNT(*) transactions,SUM(t.is_fraud) fraud_transactions,SUM(t.amount_inr) payment_value_inr FROM transactions t JOIN customers c USING(customer_id) GROUP BY 1,2,3 HAVING SUM(t.is_fraud)>0 ORDER BY 5 DESC LIMIT 50;
-- Risk score bands
SELECT CASE WHEN fraud_risk_score>=80 THEN 'High' WHEN fraud_risk_score>=50 THEN 'Medium' ELSE 'Low' END risk_band,COUNT(*) transactions,SUM(is_fraud) fraud_transactions,ROUND(100.0*SUM(is_fraud)/NULLIF(COUNT(*),0),2) observed_fraud_rate_pct FROM transactions GROUP BY 1;
-- Hourly monitoring
SELECT EXTRACT(HOUR FROM transaction_timestamp::timestamp) txn_hour,COUNT(*) transactions,SUM(is_fraud) fraud_transactions FROM transactions GROUP BY 1 ORDER BY 1;
