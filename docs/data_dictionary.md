# Uber Eats Synthetic Dataset - Data Dictionary

## Customers

| Column | Description | Data Type |
|---|---|---|
| customer_id | Unique customer identifier | String |
| age | Customer age | Integer |
| gender | Customer gender | String |
| city | Customer city | String |
| signup_date | Date customer registered | Date |

## Restaurants

| Column | Description | Data Type |
|---|---|---|
| restaurant_id | Unique restaurant identifier | String |
| restaurant_name | Restaurant name | String |
| city | Restaurant city | String |
| restaurant_category | Type of restaurant | String |
| restaurant_rating | Average restaurant rating | Float |
| avg_preparation_time | Average food preparation time | Integer |

## Orders

| Column | Description | Data Type |
|---|---|---|
| order_id | Unique order identifier | String |
| customer_id | Customer placing the order | String |
| restaurant_id | Restaurant receiving the order | String |
| order_timestamp | Date and time of order | Datetime |
| order_amount | Total order value | Float |
| number_of_items | Number of items ordered | Integer |
| order_status | Completed or cancelled | String |

## Deliveries

| Column | Description | Data Type |
|---|---|---|
| delivery_id | Unique delivery identifier | String |
| order_id | Associated order | String |
| driver_id | Driver assigned to order | String |
| delivery_distance_km | Delivery distance | Float |
| preparation_time_minutes | Restaurant preparation time | Integer |
| delivery_time_minutes | Total delivery time | Float |
| weather | Weather condition | String |
| traffic_condition | Traffic level | String |

## Drivers

| Column | Description | Data Type |
|---|---|---|
| driver_id | Unique driver identifier | String |
| age | Driver age | Integer |
| gender | Driver gender | String |
| city | Driver operating city | String |
| experience_years | Driving experience | Integer |

## Reviews

| Column | Description | Data Type |
|---|---|---|
| review_id | Unique review identifier | String |
| order_id | Associated order | String |
| customer_id | Customer who submitted review | String |
| rating | Customer rating from 1 to 5 | Integer |
| review_text | Customer feedback | String |
| review_timestamp | Review submission time | Datetime |

## Payments

| Column | Description | Data Type |
|---|---|---|
| payment_id | Unique payment identifier | String |
| order_id | Associated order | String |
| payment_method | Payment method used | String |
| order_amount | Amount paid | Float |
| tip_amount | Tip provided | Float |
| payment_status | Payment status | String |