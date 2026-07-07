import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori

df = pd.read_csv("groceries.csv")


df = df.dropna()

transactions = []

for item in df.iloc[:, 0]:
    transactions.append(str(item).split(","))

te = TransactionEncoder()
te_data = te.fit(transactions).transform(transactions)

df2 = pd.DataFrame(te_data, columns=te.columns_)

frequent_items = apriori(df2, min_support=0.3, use_colnames=True)

print("Frequent Itemsets")
print(frequent_items)