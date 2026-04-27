import unittest
import numpy as np
from src.clustering.kmeans_cluster import KMeansCluster

class TestKMeansClustering(unittest.TestCase):

    def setUp(self):
        self.data = np.array([[1, 2], [1, 4], [1, 0],
                              [4, 2], [4, 4], [4, 0]])
        self.kmeans = KMeansCluster(n_clusters=2)

    def test_fit(self):
        self.kmeans.fit(self.data)
        self.assertEqual(len(self.kmeans.get_cluster_centers()), 2)

    def test_predict(self):
        self.kmeans.fit(self.data)
        predictions = self.kmeans.predict(self.data)
        self.assertEqual(len(predictions), len(self.data))

    def test_inertia(self):
        self.kmeans.fit(self.data)
        inertia = self.kmeans.model.inertia_
        self.assertIsInstance(inertia, float)

if __name__ == '__main__':
    unittest.main()