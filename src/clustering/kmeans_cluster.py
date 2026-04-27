from sklearn.cluster import KMeans
import pandas as pd
from sklearn.preprocessing import StandardScaler

class KMeansCluster:
    def __init__(self, n_clusters=5, random_state=42):
        self.n_clusters = n_clusters
        self.model = KMeans(n_clusters=self.n_clusters, random_state=random_state, n_init=10)

    def fit(self, data):
        self.model.fit(data)
        return self.model.labels_

    def predict(self, data):
        return self.model.predict(data)

    def get_cluster_centers(self):
        return self.model.cluster_centers_

    def elbow_method(self, data, max_clusters=10):
        inertia = []
        for i in range(1, max_clusters + 1):
            kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
            kmeans.fit(data)
            inertia.append(kmeans.inertia_)
        return inertia

    def cluster_players(self, data, feature_columns=None):
        if isinstance(data, pd.DataFrame):
            if feature_columns:
                available = [col for col in feature_columns if col in data.columns]
                frame = data[available]
            else:
                frame = data.select_dtypes(include="number")
            values = frame.values
        else:
            values = data

        if len(values) == 0:
            return []
        if len(values) == 1:
            return [0]

        scaler = StandardScaler()
        scaled = scaler.fit_transform(values)
        target_clusters = max(1, min(self.n_clusters, len(values)))
        self.model = KMeans(n_clusters=target_clusters, random_state=42, n_init=10)
        return self.model.fit_predict(scaled)


def perform_kmeans_clustering(data, n_clusters=5, feature_columns=None):
    clusterer = KMeansCluster(n_clusters=n_clusters)
    return clusterer.cluster_players(data, feature_columns=feature_columns)