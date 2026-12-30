def k_means(df, K):
    means = []
    wcss = []
    for k in range(1, K):
        kmeans = KMeans(n_clusters=k, random_state=1)
        kmeans.fit(df)
        
        means.append(k)
        wcss.append(kmeans.inertia_)
        
    plt.subplots(figsize=(8, 6))
    plt.plot(means, wcss, marker='o')
    plt.title('K-Means Clustering Elbow Plot')
    plt.xlabel('Number of Clusters (k)')
    plt.ylabel('Within-Cluster Sum of Squares (J)')
    plt.grid()
    plt.show()