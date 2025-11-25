import pandas as pd
df = pd.read_csv('medici_transactions.csv')

df = pd.read_csv('medici_transactions.csv')
df.info()
df.describe()
df.head()

df['date']=pd.to_datetime(df['date'])

#How many many transactions are there? 20,000
#what columns exist? Branch, counter party, credit_account, Credit_account_2, Credit_amount, credit_amount_2, currency, date, debit_account, Debit_amount, description, id,type
#what data types are present? float, int, object
#are there missing values? yes