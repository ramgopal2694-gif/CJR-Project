import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

# -------------------------------
# K-Means implementation from scratch
# -------------------------------
class KMeansFromScratch:
    def __init__(self, n_clusters=4, max_iters=300, tol=1e-4, random_state=42):
        self.n_clusters = n_clusters
        self.max_iters = max_iters
        self.tol = tol
        self.random_state = random_state
        self.centroids = None
        self.labels = None
        self.inertia_ = None

    def _initialize_centroids(self, X):
        np.random.seed(self.random_state)
        random_indices = np.random.choice(len(X), self.n_clusters, replace=False)
        return X[random_indices]

    def _assign_clusters(self, X):
        distances = np.linalg.norm(X[:, np.newaxis] - self.centroids, axis=2)
        return np.argmin(distances, axis=1)

    def _update_centroids(self, X, labels):
        new_centroids = np.zeros((self.n_clusters, X.shape[1]))
        for k in range(self.n_clusters):
            new_centroids[k] = X[labels == k].mean(axis=0)
        return new_centroids

    def _compute_inertia(self, X, labels):
        inertia = 0.0
        for k in range(self.n_clusters):
            cluster_points = X[labels == k]
            inertia += np.sum((cluster_points - self.centroids[k]) ** 2)
        return inertia

    def fit(self, X):
        self.centroids = self._initialize_centroids(X)

        for i in range(self.max_iters):
            self.labels = self._assign_clusters(X)
            new_centroids = self._update_centroids(X, self.labels)

            # Check convergence
            centroid_shift = np.linalg.norm(self.centroids - new_centroids)
            if centroid_shift < self.tol:
                print(f"Converged at iteration {i}")
                break

            self.centroids = new_centroids

        self.inertia_ = self._compute_inertia(X, self.labels)
        return self

    def predict(self, X):
        return self._assign_clusters(X)


# -------------------------------
# Generate synthetic dataset
# -------------------------------
X, y_true = make_blobs(
    n_samples=500,
    centers=4,
    cluster_std=0.7,
    random_state=42
)

# -------------------------------
# Run K-Means from scratch
# -------------------------------
kmeans = KMeansFromScratch(n_clusters=4, max_iters=300)
kmeans.fit(X)

labels = kmeans.labels
centroids = kmeans.centroids
inertia = kmeans.inertia_

# -------------------------------
# Evaluation metrics
# -------------------------------
sil_score = silhouette_score(X, labels)

print("Final Results")
print("-------------")
print(f"Inertia (WCSS): {inertia:.2f}")
print(f"Silhouette Score: {sil_score:.4f}")

# -------------------------------
# Visualization
# -------------------------------
plt.figure(figsize=(8, 6))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=30, alpha=0.7)
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    c="red",
    s=200,
    marker="X",
    label="Centroids"
)
plt.title("K-Means Clustering (Implemented from Scratch)")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
