from scipy.cluster.hierarchy import dendrogram, linkage
from matplotlib import pyplot as plt

X = [[1],[2],[5],[8],[10]]
dendrogram(linkage(X, method='ward'))
plt.show()