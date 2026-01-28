import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_retail_data.csv")  
print(df.isnull().sum())
print(df.duplicated().sum())
print("Before", len(df))
df = df.drop_duplicates()
print("After", len(df))

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
if 'TotalPrice' not in df.columns:
    df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
    'InvoiceNo': 'count',
    'TotalPrice': 'sum'
})
rfm.rename(columns={'InvoiceDate':'Recency', 'InvoiceNo':'Frequency', 'TotalPrice':'Monetary'}, inplace=True)

rfm = rfm.dropna(subset=['Recency','Frequency','Monetary'])
rfm["R_score"] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1])
rfm["F_score"] = pd.qcut(rfm["Frequency"], 4, labels=[1,2,3,4])
rfm["M_score"] = pd.qcut(rfm["Monetary"], 4, labels=[1,2,3,4])
rfm['RFM_Score'] = rfm['R_score'].astype(str) + rfm['F_score'].astype(str) + rfm['M_score'].astype(str)

def segment_customer(row):
    if int(row['F_score']) >= 3 and int(row['R_score']) >= 3:
        return 'Loyal'
    elif int(row['F_score']) <= 2 and int(row['R_score']) >= 3:
        return 'High-Spender'
    elif int(row['F_score']) <= 2 and int(row['R_score']) <= 2:
        return 'Churned'
    else:
        return 'Low-Value'

rfm['Segment'] = rfm.apply(segment_customer, axis=1)

def recommend(segment):
    if segment == 'Loyal':
        return 'Offer Loyalty Discount'
    elif segment == 'High-Spender':
        return 'Upsell Premium Products'
    elif segment == 'Churned':
        return 'Send Retention Campaign'
    else:
        return 'Engage with Promotions'

rfm['Recommendation'] = rfm['Segment'].apply(recommend)

plt.figure(figsize=(10,6))
sns.scatterplot(data=rfm, x='Recency', y='Frequency', hue='Segment', palette='Set2')
plt.title("Customer Segments: Recency vs Frequency")
plt.show()

plt.figure(figsize=(10,6))
sns.boxplot(data=rfm, x='Segment', y='Monetary', palette='Set3')
plt.title("Monetary Distribution per Segment")
plt.show()

print(rfm.head())



