from sklearn.cluster import KMeans
import numpy as np

def run_kmeans():
    data = np.random.rand(50, 5)
    kmeans = KMeans(n_clusters=3)
    kmeans.fit(data)
    print("Cluster labels:", kmeans.labels_)
