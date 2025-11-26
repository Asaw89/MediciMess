import pandas as pd
import numpy as np
from datetime import date, datetime

df = pd.read_csv('medici_transactions.csv')

df = pd.read_csv('medici_transactions.csv')
df.info()
df.describe()
df.head()
df.tail()

#How many many transactions are there? 20,000
#what columns exist? Branch, counter party, credit_account, Credit_account_2, Credit_amount, credit_amount_2, currency, date, debit_account, Debit_amount, description, id,type
#what data types are present? float, int, object
#are there missing values? yes

df['date'] = pd.to_datetime(df['date'], format='ISO8601')