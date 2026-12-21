from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X = [
    [150, 7.0], [170, 7.4], [140, 6.8],
    [110, 4.0], [120, 3.8], [105, 4.2]
]

model = KMeans(n_clusters=2, random_state=42, n_init=10)
pred = model.fit_predict(X)

print("Clusters:", pred)
print("Accuracy-like Score:", silhouette_score(X, pred) * 100, "%")