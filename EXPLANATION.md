## Explanation file as part of task 2

First issue: the file was running PCA on the original data instead of the standardised data with the line of code "Z = pca.fit_transform(X)". This was changed to "Z = pca.fit_transform(X_std)" to use the transformed data X_std.

Second issue: the two principal components being retained were the ones with the least explained variance (argsort was sorting from smallest to largest) with "indices = np.argsort(pca.explained_variance_ratio_) Z_reduced = Z[:, indices[:2]]". This was changed to "Z_reduced = Z[:, :2]" to ensure the components were the two with the most explained variance. Scikit-Learn already orders PCA components from highest to lowest by default so no need to sort them.

Third Issue: K-means clustering is being performed on the standardised data with the line of code "labels, centroids = kmeans(X_std, k=3, random_state=42)". This was changed to run the clustering on the reduced data as the demo file intends to do with the line "labels, centroids = kmeans(Z_reduced, k=3, random_state=42)".

Fourth Issue: The plotting was colouring the points by their index (row order), instead of colouring by which cluster they belong to. The line of code "plt.scatter(Z_reduced[:, 0], Z_reduced[:, 1], c=range(len(labels)), cmap='viridis', s=15)" was changed to "plt.scatter(Z_reduced[:, 0], Z_reduced[:, 1], c=labels, cmap='viridis', s=15)" to ensure the points were coloured correctly.

Overview of what the corrected script does: The demo file cluster_plot.py standardises the features before PCA, selects the two components with the highest variance, and runs 3-means clustering on the now two dimensional data. The plot colors points by their cluster labels and displays centroids in the same PCA space plot.