from sklearn.cluster import DBSCAN

X = [[1,2],[2,2],[2,3],[8,7],[8,8],[25,80]]
print(DBSCAN(eps=2, min_samples=2).fit_predict(X))