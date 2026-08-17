# Uber Eats Operational & Customer Intelligence System

## Project Overview

This project develops an end-to-end machine learning and analytics
solution for a food-delivery marketplace.

The project focuses on:

- Customer and restaurant segmentation
- Customer sentiment analysis
- Delivery time / tip prediction
- Hourly demand forecasting
- Business insight generation

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Statsmodels
- Prophet# Uber Eats Operational & Customer Intelligence System

## Capstone Project

This project is an end-to-end Machine Learning system designed to
analyze operational and customer data for a food-delivery platform.

The project covers:

- Synthetic data generation
- Prompt engineering
- Customer segmentation
- Restaurant segmentation
- NLP-based customer feedback analysis
- Sentiment analysis
- Delivery-time prediction
- Tip prediction
- Hourly demand forecasting
- End-to-end ML pipeline development
- Business insights
- Git workflow and documentation

---

# Project Objectives

The main objectives of this project are:

1. Generate realistic synthetic operational and customer data.
2. Segment customers and restaurants using clustering techniques.
3. Analyze customer reviews using NLP and sentiment analysis.
4. Predict delivery time or tip amount using regression models.
5. Forecast hourly order demand using time-series models.
6. Translate ML results into actionable business insights.
7. Maintain a systematic Git-based development workflow.

---

# Dataset

Seven linked synthetic datasets are generated:

| Dataset | Description |
|---|---|
| Customers | Customer demographic and signup information |
| Restaurants | Restaurant information and operational characteristics |
| Drivers | Delivery driver information |
| Orders | Customer orders and order details |
| Deliveries | Delivery distance, preparation time, traffic, weather and delivery time |
| Reviews | Customer ratings and review text |
| Payments | Payment method, order amount, tip and payment status |

All datasets are synthetic and contain no real customer information.

---

# Project Structure

```text
uber-eats-ml-capstone/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   └── data_generation.py
│
├── notebooks/
│
├── docs/
│   ├── data_dictionary.md
│   └── prompt_engineering.md
│
├── models/
│
├── reports/
│
├── presentation/
│
├── .gitignore
├── README.md
└── requirements.txt
- Matplotlib
- Seaborn
- Git

## Day 1

Day 1 focuses on:

- Git setup
- Project structure
- Synthetic data generation
- Prompt engineering
- Data schema design
- Data dictionary

## Dataset

Synthetic datasets were generated for:

- Customers
- Restaurants
- Orders
- Deliveries
- Drivers
- Reviews
- Payments


## Day 2 - Customer & Restaurant Segmentation

### Objective

The objective of Day 2 was to understand different types of Uber Eats
customers and restaurants based on their behavior, business performance,
and operational characteristics.

### Customer Segmentation

Customer-level features were created using order, review, and payment data.

The following features were used:

- Total orders
- Total spend
- Average order value
- Average items per order
- Average rating
- Total tips

The customer features were standardized before grouping.

#### Customer K-Means Results

Different numbers of groups were tested.

The best result was:

- Number of clusters: 2
- Silhouette score: 0.2699

The two customer groups were interpreted as:

**Cluster 0 - Higher-value / frequent customers**

- Average orders: 8.74
- Average spend: 5,554.00
- Average order value: 645.68
- Average rating: 4.01
- Average tips: 476.71

**Cluster 1 - Lower-value / occasional customers**

- Average orders: 4.93
- Average spend: 2,746.46
- Average order value: 567.99
- Average rating: 3.96
- Average tips: 228.72

#### Customer Business Insights

The higher-value customer group can be targeted with:

- Loyalty programs
- Personalized recommendations
- Retention campaigns
- Premium offers

The lower-value customer group can be targeted with:

- Re-engagement campaigns
- Discounts
- Personalized promotions
- Incentives to increase order frequency

### Customer DBSCAN

DBSCAN was also tested to identify unusual customer behavior.

The selected configuration produced:

- 2 clusters
- Silhouette score: 0.3228
- 906 noise points
- 30.2% noise

Although DBSCAN produced a higher silhouette score, 30.2% of customers
were classified as noise. Therefore, K-Means was considered more practical
for complete customer segmentation, while DBSCAN was useful for identifying
unusual customer behavior.

### Customer PCA

PCA was used to create a two-dimensional representation of the customer
features for visualization.

Results:

- PC1 explained variance: 47.95%
- PC2 explained variance: 17.01%
- Total explained variance: 64.97%

---

### Restaurant Segmentation

Restaurant-level features were created to capture both business and
operational performance.

The following features were used:

- Total orders
- Total revenue
- Average order value
- Average rating
- Average preparation time
- Average delivery time

#### Restaurant K-Means Results

Different numbers of groups were tested.

The best result was:

- Number of clusters: 2
- Silhouette score: 0.2381

**Cluster 0 - Higher-volume but slower restaurants**

- Average orders: 68.96
- Average revenue: 42,107.81
- Average order value: 610.57
- Average rating: 4.02
- Average preparation time: 32.20 minutes
- Average delivery time: 79.69 minutes

**Cluster 1 - Faster, slightly lower-volume restaurants**

- Average orders: 64.64
- Average revenue: 38,634.54
- Average order value: 597.68
- Average rating: 4.01
- Average preparation time: 17.28 minutes
- Average delivery time: 64.08 minutes

#### Restaurant Business Insights

The first restaurant group generates slightly higher orders and revenue
but has significantly longer preparation and delivery times.

The second group generates slightly lower business volume but operates
considerably faster.

The ratings of both groups are almost identical, so the main difference
between the groups is operational speed and business volume rather than
customer rating.

Potential business actions include:

- Improving preparation processes
- Monitoring peak-hour restaurant capacity
- Identifying operational bottlenecks
- Helping slower restaurants improve order handling

### Restaurant DBSCAN

DBSCAN was tested with multiple values of `eps`.

The results did not provide a practical restaurant segmentation.

At `eps = 1.0`:

- 6 clusters
- Silhouette score: 0.3251
- 71.67% of restaurants classified as noise

At `eps = 1.1`:

- 3 clusters
- Silhouette score: 0.0352
- 48.67% of restaurants classified as noise

Because DBSCAN produced a very high percentage of noise and poor
separation at other settings, K-Means was selected as the primary
restaurant segmentation approach.

### Restaurant PCA

PCA was applied to the restaurant features to create a two-dimensional
visual representation of the restaurant segments.

---

## Day 2 Key Takeaways

- Customer behavior can be divided into two practical groups.
- Higher-value customers should be prioritized for retention and loyalty.
- Lower-value customers can be targeted through re-engagement strategies.
- Restaurants can be differentiated by business performance and operational speed.
- Some higher-revenue restaurants also have considerably longer preparation
  and delivery times.
- DBSCAN was useful for identifying unusual observations but was not selected
  as the primary segmentation method.
- K-Means provided the most practical complete segmentation for both
  customers and restaurants.