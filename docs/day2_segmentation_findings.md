# Day 2 - Customer and Restaurant Segmentation

## 1. Objective

The objective of Day 2 was to apply unsupervised machine learning techniques
to segment Uber Eats customers and restaurants based on their behavioral,
business, and operational characteristics.

The main techniques used were:

- K-Means Clustering
- DBSCAN Clustering
- PCA for visualization
- Silhouette Score for cluster evaluation

---

# 2. Customer Segmentation

## Customer Features

The following behavioral features were created for each customer:

- total_orders
- total_spend
- average_order_value
- average_items_per_order
- average_rating
- total_tips

Customer IDs were not used as machine learning features because they are
identifiers and do not represent customer behavior.

## Feature Scaling

StandardScaler was used before clustering because the customer features
have different numerical ranges.

## K-Means

K values from 2 to 10 were tested using silhouette scores.

The best result was:

- K = 2
- Silhouette Score = 0.2699

### Customer Cluster Distribution

- Cluster 0: 1,368 customers (45.6%)
- Cluster 1: 1,632 customers (54.4%)

### Customer Cluster Profile

| Feature | Cluster 0 | Cluster 1 |
|---|---:|---:|
| Total Orders | 8.74 | 4.93 |
| Total Spend | 5554.00 | 2746.46 |
| Average Order Value | 645.68 | 567.99 |
| Average Items Per Order | 4.48 | 4.48 |
| Average Rating | 4.01 | 3.96 |
| Total Tips | 476.71 | 228.72 |

### Business Interpretation

Cluster 0 represents higher-value and more frequent customers because
they have higher order frequency, spending, average order value, and tips.

Cluster 1 represents lower-value and more occasional customers.

Potential actions for Cluster 0 include loyalty programs, retention
campaigns, personalized recommendations, and premium offers.

Potential actions for Cluster 1 include targeted discounts, re-engagement
campaigns, and incentives to increase order frequency.

---

# 3. Customer DBSCAN

DBSCAN was also tested to identify dense customer groups and unusual
customer behavior.

Multiple eps values were tested.

The selected useful configuration was:

- eps = 0.7
- min_samples = 10
- 2 clusters
- Silhouette Score = 0.3228
- Noise = 906 customers
- Noise Percentage = 30.2%

DBSCAN produced a higher silhouette score than K-Means for the clustered
customers, but 30.2% of customers were classified as noise.

Therefore, K-Means was considered more practical for complete customer
segmentation, while DBSCAN can be useful for identifying unusual customer
behavior.

---

# 4. Customer PCA

PCA was used to reduce the six customer features to two dimensions for
visualization.

The results were:

- PC1 = 47.95%
- PC2 = 17.01%
- Total explained variance = 64.97%

The PCA visualization was used to visually inspect the customer clusters.

---

# 5. Restaurant Segmentation

## Restaurant Features

The following features were created for each restaurant:

- total_orders
- total_revenue
- average_order_value
- average_rating
- average_preparation_time
- average_delivery_time

Restaurant IDs were not used as machine learning features.

## Feature Scaling

StandardScaler was applied before clustering.

## K-Means

K values from 2 to 10 were tested.

The best result was:

- K = 2
- Silhouette Score = 0.2381

### Restaurant Cluster Profile

| Feature | Cluster 0 | Cluster 1 |
|---|---:|---:|
| Total Orders | 68.96 | 64.64 |
| Total Revenue | 42107.81 | 38634.54 |
| Average Order Value | 610.57 | 597.68 |
| Average Rating | 4.02 | 4.01 |
| Average Preparation Time | 32.20 | 17.28 |
| Average Delivery Time | 79.69 | 64.08 |

### Business Interpretation

Cluster 0 represents higher-volume and higher-revenue restaurants,
but these restaurants have significantly longer preparation and
delivery times.

Cluster 1 represents restaurants with slightly lower volume and
revenue but considerably faster preparation and delivery.

The ratings between the two groups are almost identical, so the main
difference between the clusters is operational performance rather than
customer rating.

---

# 6. Restaurant DBSCAN

DBSCAN was tested using multiple eps values.

The initial values produced either no clusters or excessive noise.

At eps = 1.0:

- 6 clusters
- 215 noise restaurants
- 71.67% noise
- Silhouette Score = 0.3251

Although the silhouette score was higher than K-Means, the extremely
high percentage of noise made this configuration impractical for
complete restaurant segmentation.

At eps = 1.1:

- 3 clusters
- 146 noise restaurants
- 48.67% noise
- Silhouette Score = 0.0352

This indicated poor cluster separation.

At higher eps values, DBSCAN eventually produced only one cluster.

Therefore, K-Means was selected as the primary restaurant segmentation
method, while DBSCAN was retained as a comparative method.

---

# 7. Restaurant PCA

PCA was applied to reduce the six restaurant features to two dimensions
for visualization.

The PCA output was generated and saved for further analysis.

---

# 8. Overall Day 2 Conclusion

K-Means provided the most practical segmentation for both customers
and restaurants because it assigned every observation to a segment.

DBSCAN was valuable as a secondary technique because it helped identify
potentially unusual observations, but high noise percentages made it
less suitable as the primary segmentation approach.

The segmentation results provide business insights that can be used
for customer retention, targeted marketing, restaurant operational
improvement, and service optimization.

