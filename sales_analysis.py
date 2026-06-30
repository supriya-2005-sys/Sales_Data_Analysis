import pandas as pd

df=pd.read_csv('sales_data.csv')
print(df.head())
print(df.info())
print(df.shape)
print(df.isnull().sum())
df=df.dropna().drop_duplicates()
print(df.describe())
if 'Total_Sales' in df.columns:
 print(df['Total_Sales'].sum())
