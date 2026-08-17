# Uber Eats Operational & Customer Intelligence System

# Day 1 - Data Dictionary

## Project Overview

This document describes the synthetic datasets generated for the
Uber Eats Operational & Customer Intelligence System capstone.

The project contains seven linked datasets:

1. Customers
2. Restaurants
3. Drivers
4. Orders
5. Deliveries
6. Reviews
7. Payments

The datasets are designed to support:

- Customer segmentation
- Restaurant segmentation
- NLP sentiment analysis
- Delivery-time prediction
- Tip prediction
- Hourly demand forecasting

---

# 1. Customers

File:

`data/raw/customers.csv`

Rows: 3,000

| Column | Description |
|---|---|
| customer_id | Unique identifier for each customer |
| age | Age of the customer |
| gender | Customer gender |
| city | Customer's city |
| signup_date | Date when the customer registered |

Primary Key:

`customer_id`

---

# 2. Restaurants

File:

`data/raw/restaurants.csv`

Rows: 300

| Column | Description |
|---|---|
| restaurant_id | Unique identifier for each restaurant |
| restaurant_name | Name assigned to the synthetic restaurant |
| city | Restaurant's city |
| restaurant_category | Food category of the restaurant |
| restaurant_rating | Average restaurant rating |
| avg_preparation_time | Average time required by the restaurant to prepare an order |

Primary Key:

`restaurant_id`

---

# 3. Drivers

File:

`data/raw/drivers.csv`

Rows: 800

| Column | Description |
|---|---|
| driver_id | Unique identifier for each delivery driver |
| age | Driver age |
| gender | Driver gender |
| city | Driver's operating city |
| experience_years | Number of years the driver has been active |

Primary Key:

`driver_id`

---

# 4. Orders

File:

`data/raw/orders.csv`

Rows: 20,000

| Column | Description |
|---|---|
| order_id | Unique identifier for each order |
| customer_id | Customer who placed the order |
| restaurant_id | Restaurant receiving the order |
| order_timestamp | Date and time when the order was placed |
| order_amount | Monetary value of the order |
| number_of_items | Number of items in the order |
| order_status | Status of the order |

Primary Key:

`order_id`

Foreign Keys:

- `customer_id` → Customers
- `restaurant_id` → Restaurants

---

# 5. Deliveries

File:

`data/raw/deliveries.csv`

Rows: 18,410

| Column | Description |
|---|---|
| delivery_id | Unique identifier for each delivery |
| order_id | Order associated with the delivery |
| driver_id | Driver assigned to the delivery |
| delivery_distance_km | Distance travelled for the delivery |
| preparation_time_minutes | Restaurant preparation time |
| delivery_time_minutes | Total delivery time |
| weather | Weather condition during delivery |
| traffic_condition | Traffic condition during delivery |

Primary Key:

`delivery_id`

Foreign Keys:

- `order_id` → Orders
- `driver_id` → Drivers

Note:

Cancelled orders do not receive a delivery record, which is why the
number of delivery records is lower than the number of orders.

---

# 6. Reviews

File:

`data/raw/reviews.csv`

Rows: 14,922

| Column | Description |
|---|---|
| review_id | Unique identifier for each review |
| order_id | Order associated with the review |
| customer_id | Customer who submitted the review |
| rating | Customer rating from 1 to 5 |
| review_text | Synthetic customer feedback |
| review_timestamp | Date and time when the review was submitted |

Primary Key:

`review_id`

Foreign Keys:

- `order_id` → Orders
- `customer_id` → Customers

This dataset will be used for NLP and sentiment analysis.

---

# 7. Payments

File:

`data/raw/payments.csv`

Rows: 20,000

| Column | Description |
|---|---|
| payment_id | Unique identifier for each payment |
| order_id | Order associated with the payment |
| payment_method | Method used for payment |
| order_amount | Original order amount |
| tip_amount | Tip given by the customer |
| payment_status | Status of the payment |

Primary Key:

`payment_id`

Foreign Key:

- `order_id` → Orders

This dataset will support tip analysis and prediction.

---

# Dataset Relationships

The main relationships between the tables are:

Customers
    |
    | customer_id
    ↓
Orders
    |
    | order_id
    ├──────────────→ Deliveries
    |
    ├──────────────→ Reviews
    |
    └──────────────→ Payments

Restaurants
    |
    | restaurant_id
    ↓
Orders

Drivers
    |
    | driver_id
    ↓
Deliveries

---

# ML Usage

## Customer Segmentation

Primary datasets:

- Customers
- Orders

Potential features:

- Number of orders
- Total spending
- Average order value
- Ordering frequency

Models:

- K-Means
- DBSCAN

---

## Restaurant Segmentation

Primary datasets:

- Restaurants
- Orders
- Deliveries

Potential features:

- Number of orders
- Revenue
- Average rating
- Preparation time
- Delivery performance

Models:

- K-Means
- DBSCAN

---

## Sentiment Analysis

Primary dataset:

`reviews.csv`

Important fields:

- rating
- review_text

Techniques:

- Text preprocessing
- TF-IDF
- Naive Bayes
- SVM
- VADER

---

## Delivery-Time Prediction

Primary datasets:

- Orders
- Deliveries

Potential features:

- order amount
- number of items
- delivery distance
- preparation time
- weather
- traffic condition

Target:

`delivery_time_minutes`

Models:

- Linear Regression
- Random Forest
- Ridge
- Lasso

---

## Tip Prediction

Primary datasets:

- Orders
- Deliveries
- Payments

Target:

`tip_amount`

---

## Demand Forecasting

Primary dataset:

`orders.csv`

The `order_timestamp` field will be aggregated into hourly order counts.

Models:

- ARIMA
- Prophet


