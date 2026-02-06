import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score


class KMeansFromScratch:
    def __init__(self, n_clusters=4, max_iter=300, tol=1e-4, random_state=42):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.tol = tol
        self.random_state = random_state
        self.centroids = None
        self.labels = None
        self.inertia_ = None

    def _initialize_centroids(self, X):
        np.random.seed(self.random_state)
        random_indices = np.random.choice(len(X), self.n_clusters, replace=False)
        self.centroids = X[random_indices]

    def _assign_clusters(self, X):
        distances = np.linalg.norm(X[:, np.newaxis] - self.centroids, axis=2)
        return np.argmin(distances, axis=1)

    def _update_centroids(self, X, labels):
        new_centroids = []
        for k in range(self.n_clusters):
            cluster_points = X[labels == k]
            if len(cluster_points) == 0:
                new_centroids.append(self.centroids[k])
            else:
                new_centroids.append(cluster_points.mean(axis=0))
        return np.array(new_centroids)

    def _calculate_inertia(self, X, labels):
        inertia = 0.0
        for k in range(self.n_clusters):
            cluster_points = X[labels == k]
            inertia += np.sum((cluster_points - self.centroids[k]) ** 2)
        return inertia

    def fit(self, X):
        self._initialize_centroids(X)

        for i in range(self.max_iter):
            labels = self._assign_clusters(X)
            new_centroids = self._update_centroids(X, labels)

            centroid_shift = np.linalg.norm(self.centroids - new_centroids)

            if centroid_shift < self.tol:
                print(f"Converged after {i+1} iterations.")
                break

            self.centroids = new_centroids

        self.labels = self._assign_clusters(X)
        self.inertia_ = self._calculate_inertia(X, self.labels)

    def predict(self, X):
        return self._assign_clusters(X)


def main():
    # -------------------------------
    # 1. Generate Synthetic Dataset
    # -------------------------------
    X, _ = make_blobs(
        n_samples=500,
        centers=4,
        cluster_std=0.60,
        random_state=42
    )

    # -------------------------------
    # 2. Run K-Means from Scratch
    # -------------------------------
    kmeans = KMeansFromScratch(n_clusters=4)
    kmeans.fit(X)

    # -------------------------------
    # 3. Evaluation Metrics
    # -------------------------------
    inertia = kmeans.inertia_
    silhouette = silhouette_score(X, kmeans.labels)

    print("\n--- Clustering Results ---")
    print(f"Final Inertia (WCSS): {inertia:.4f}")
    print(f"Silhouette Score: {silhouette:.4f}")

    # -------------------------------
    # 4. Visualization
    # -------------------------------
    sns.set(style="whitegrid")
    plt.figure(figsize=(8, 6))

    plt.scatter(
        X[:, 0],
        X[:, 1],
        c=kmeans.labels,
        cmap="viridis",
        s=50,
        alpha=0.7,
        label="Data Points"
    )

    plt.scatter(
        kmeans.centroids[:, 0],
        kmeans.centroids[:, 1],
        c="red",
        s=200,
        marker="X",
        label="Centroids"
    )

    plt.title("K-Means Clustering from Scratch")
    plt.xlabel("Feature 1")
    plt.ylabel("Feature 2")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
