### Implementing and Evaluating K-Means Clustering from Scratch

This project demonstrates the implementation of the **K-Means clustering algorithm from scratch** using Python and NumPy, without relying on scikit-learn’s built-in KMeans. Synthetic data is generated using `make_blobs` to form well-separated clusters, allowing the algorithm’s centroid initialization, assignment, and update steps to be clearly observed.

The model is evaluated using **Within-Cluster Sum of Squares (Inertia)** and the **Silhouette Score** to assess clustering quality. A final 2D visualization is produced to show the clustered data points along with the learned centroids.

### How to Run

```bash
python kmeans_from_scratch.py
```

### Dependencies

* numpy
* matplotlib
* seaborn
* scikit-learn
