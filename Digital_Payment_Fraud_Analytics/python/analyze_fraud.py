from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'; OUT=ROOT/'reports'; OUT.mkdir(exist_ok=True)
tx=pd.read_csv(DATA/'transactions.csv',parse_dates=['transaction_timestamp']); cu=pd.read_csv(DATA/'customers.csv'); me=pd.read_csv(DATA/'merchants.csv')
df=tx.merge(cu,on='customer_id').merge(me,on='merchant_id')
k=pd.DataFrame([{'total_transactions':len(df),'total_payment_value_inr':round(df.amount_inr.sum(),2),'fraud_transactions':int(df.is_fraud.sum()),'fraud_rate_pct':round(df.is_fraud.mean()*100,2),'fraud_value_inr':round(df.loc[df.is_fraud.eq(1),'amount_inr'].sum(),2),'approval_rate_pct':round((df.transaction_status.eq('Approved').mean()*100),2),'average_transaction_value_inr':round(df.amount_inr.mean(),2)}]); k.to_csv(OUT/'kpi_summary.csv',index=False)
df['month']=df.transaction_timestamp.dt.to_period('M').astype(str)
monthly=df.groupby('month').agg(transactions=('transaction_id','count'),payment_value_inr=('amount_inr','sum'),fraud_transactions=('is_fraud','sum')).reset_index(); monthly['fraud_rate_pct']=100*monthly.fraud_transactions/monthly.transactions; monthly.to_csv(OUT/'monthly_trends.csv',index=False)
for col,fn in [('payment_method','fraud_by_payment_method.csv'),('channel','fraud_by_channel.csv'),('category','fraud_by_merchant_category.csv'),('merchant_risk_tier','fraud_by_merchant_risk.csv'),('device_type','fraud_by_device.csv'),('transaction_city','fraud_by_city.csv'),('kyc_status','fraud_by_kyc_status.csv')]:
 g=df.groupby(col).agg(transactions=('transaction_id','count'),fraud_transactions=('is_fraud','sum'),payment_value_inr=('amount_inr','sum')).reset_index(); g['fraud_rate_pct']=100*g.fraud_transactions/g.transactions; g.to_csv(OUT/fn,index=False)
fig,ax=plt.subplots(figsize=(11,5)); ax.bar(monthly.month,monthly.payment_value_inr/1e6); ax.set(title='Monthly Payment Value',ylabel='INR million'); ax.tick_params(axis='x',rotation=45); fig.tight_layout(); fig.savefig(OUT/'monthly_payment_value.png',dpi=160); plt.close(fig)
p=pd.read_csv(OUT/'fraud_by_payment_method.csv').sort_values('fraud_rate_pct',ascending=False); fig,ax=plt.subplots(figsize=(8,5)); ax.bar(p.payment_method,p.fraud_rate_pct); ax.set(title='Fraud Rate by Payment Method',ylabel='Fraud rate (%)'); fig.tight_layout(); fig.savefig(OUT/'fraud_by_payment_method.png',dpi=160); plt.close(fig)
print(k.to_string(index=False))
