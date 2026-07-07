

from sklearn.cluster import KMeans; import pandas as pd
X = pd.read_csv("Mall_Customers.csv")[['Annual Income (k$)','Spending Score (1-100)']]
k = KMeans(n_clusters=5, random_state=0).fit(X)
print(k.labels_)