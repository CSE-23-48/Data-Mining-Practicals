import pandas as pd
from pyECLAT import ECLAT

df = pd.read_csv("groceries.csv")
df = df.dropna()

transactions = []

for item in df.iloc[:, 0]:
    transactions.append(str(item).split(","))

max_len = max(len(t) for t in transactions)

for t in transactions:
    t.extend([None] * (max_len - len(t)))

data = pd.DataFrame(transactions)

eclat = ECLAT(data=data)

indexes, support = eclat.fit(min_support=0.2,
                             min_combination=1,
                             max_combination=2)

print("ECLAT RESULTS")
print(support)