<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 4: Unsupervised Learning

## Overview:
K-Means clustering is a popular algorithm used in unsupervised machine learning to group data points into clusters based on their similarities. Imagine you have a bunch of dots on a piece of paper, and you want to group them into clusters based on how close they are to each other. K-Means clustering does exactly that. In simple terms, K-Means clustering groups similar data points together into clusters by iteratively adjusting the cluster centers until they no longer change much. It's like trying to find the best meeting points for groups of friends scattered around a city — you keep adjusting until everyone is close to their designated meeting spot.

### Objective:
- To introduce participants to unsupervised learning, specifically clustering, using Google Colab and scikit-learn.

### Material And Prep:
1. Google account
2. Basic understanding of Python programming
3. Familiarity with Google Colab

### Key Terms:
- Unsupervised Learning
- Models
- Probabilities
- K-Meansrelationship
- Clustering

## Activity (40 minutes)
***Setup Google Colab:***

- Open Google Colab (colab.research.google.com) in your web browser.
- Create a new Python3 notebook.

***Import Libraries:***
1. In the first cell of the notebook, import necessary libraries:

```code
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans 
```

2. Generate Synthetic Data:
Generate some synthetic data points using make_blobs() function:

```code
X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)
```

3. Visualize Data:
Plot the generated data points to visualize them:

```code
plt.scatter(X[:, 0], X[:, 1], s=50)
plt.xlabel('X1')
plt.ylabel('X2')
plt.title('Synthetic Data')
plt.show()
```

4. Perform K-Means Clustering:
Perform K-Means clustering on the data:

```code
kmeans = KMeans(n_clusters=4)
kmeans.fit(X)
```

5. Visualize Clusters:
Plot the data points with cluster centroids:

```code
plt.scatter(X[:, 0], X[:, 1], c=kmeans.labels_, s=50, cmap='viridis')
centers = kmeans.cluster_centers_
plt.scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.75)
plt.xlabel('X1')
plt.ylabel('X2')
plt.title('Clustered Data')
plt.show()
```

- Optional: Explore further by changing the number of clusters and observing how the clustering changes.

## Key Considerations
- How the concept of unsupervised learning and how K-Means clustering algorithm works.
- What exactly does K-means do for AI
