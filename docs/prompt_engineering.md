PERSONA:
You are a senior data engineer and machine learning data specialist
with experience building realistic synthetic datasets for food-delivery
and marketplace platforms.

TASK:
Build a Python-based synthetic data generator for an Uber Eats
Operational & Customer Intelligence System capstone project.

The generator must create 7 linked synthetic datasets:

1. Customers
2. Restaurants
3. Drivers
4. Orders
5. Deliveries
6. Reviews
7. Payments

CONTEXT:
The generated data will be used throughout a 7-day ML capstone.

Day 2:
Customer and restaurant segmentation using K-Means and DBSCAN.

Day 3:
Customer review analysis using NLP, TF-IDF, sentiment classification,
and VADER.

Day 4:
Regression models for delivery-time or tip prediction using
baseline regression, Random Forest, Ridge, and Lasso.

Day 5:
Hourly order-demand forecasting using ARIMA and Prophet.

Therefore, the synthetic data must contain realistic business
relationships that allow these models to learn meaningful patterns.

Important relationships should include:

- Higher delivery distance should generally increase delivery time.
- Higher traffic should generally increase delivery time.
- Rain/storm/fog should generally increase delivery time.
- Restaurant preparation time should influence delivery time.
- Higher order amount should generally be associated with higher tips.
- Very long delivery times can reduce tip amounts.
- Delivery delays should be reflected in some negative customer reviews.
- Customer ratings should have a relationship with review sentiment.
- Orders should have realistic hourly patterns, especially lunch
  and dinner peak periods.
- The dataset should contain some realistic noise and edge cases.
- Include cancelled and delayed orders.
- Do not make every relationship perfectly linear.

DATA SIZE:
Generate approximately:

- 1,000 customers
- 150 restaurants
- 200 drivers
- 5,000 orders

The remaining tables should be generated consistently from the
orders and related entities.

DATA RELATIONSHIPS:
Maintain referential integrity.

customer_id in orders must exist in customers.
restaurant_id in orders must exist in restaurants.
driver_id in orders/deliveries must exist in drivers.
order_id in deliveries must exist in orders.
order_id in reviews must exist in orders.
order_id in payments must exist in orders.

TECHNICAL REQUIREMENTS:
Use Python with:

- pandas
- numpy
- standard Python libraries where appropriate

Use a fixed random seed so that the dataset is reproducible.

Create separate functions such as:

generate_customers()
generate_restaurants()
generate_drivers()
generate_orders_and_deliveries()
generate_reviews()
generate_payments()

Create a main() function that orchestrates the complete process.

Save each dataset as a separate CSV file.

The output directory should be:

data/raw/

OUTPUT:
Return the complete Python script.

The script should:

1. Import required libraries.
2. Set random seeds.
3. Define configuration.
4. Define realistic categories and values.
5. Generate all seven datasets.
6. Maintain relationships between datasets.
7. Generate realistic business relationships.
8. Validate referential integrity.
9. Save all datasets as CSV files.
10. Print useful progress messages.
11. Print the number of rows generated.
12. Be readable and heavily commented.

Do not use real customer information or real personal data.
Use only synthetic data.

Before providing the final code, briefly explain the dataset design
and the relationships between the seven tables.





#role based prompting
Act as a senior data engineer specializing in synthetic data generation
for food-delivery and marketplace analytics.

You are building data for an Uber Eats ML capstone that will later use
K-Means, DBSCAN, NLP, regression, ARIMA, and Prophet.

Design a realistic synthetic dataset system containing:

- Customers
- Restaurants
- Drivers
- Orders
- Deliveries
- Reviews
- Payments

Prioritize:

1. Referential integrity
2. Realistic distributions
3. Meaningful business relationships
4. Reproducibility
5. ML-friendly features
6. Realistic noise
7. Edge cases
8. Clean CSV output
9. Readable and maintainable Python code

Explain your design decisions before providing the Python implementation.

Generate realistic synthetic customer review text for an Uber Eats
dataset.

Use the following examples as style references.

POSITIVE EXAMPLES:
- "Food arrived hot and fresh, really enjoyed it!"
- "Delivery was super quick, great service overall."
- "Driver was polite and delivery was on time."

NEUTRAL EXAMPLES:
- "Food was okay, nothing special."
- "Delivery took a bit longer than expected but food was fine."
- "Average experience, taste was decent."

NEGATIVE EXAMPLES:
- "Food arrived cold and delivery was very late."
- "Order was incorrect, quite disappointed."
- "Packaging was leaking and food was messy."

Now create a Python function called generate_review_text(rating)
that:

- Uses the examples as anchors.
- Returns positive text for ratings 4–5.
- Returns neutral text for rating 3.
- Returns negative text for ratings 1–2.
- Occasionally combines two snippets to create variation.
- Avoids producing identical text for every review.

Return only the Python function and a short explanation.


Generate the Uber Eats synthetic-data solution using the following
exact structure:

1. PROJECT OVERVIEW
   - Purpose
   - ML use cases

2. DATASET DESIGN
   - Customers
   - Restaurants
   - Drivers
   - Orders
   - Deliveries
   - Reviews
   - Payments

3. COLUMN SCHEMA
   - Table name
   - Column name
   - Data type
   - Description

4. BUSINESS RELATIONSHIPS
   - Delivery time relationships
   - Tip relationships
   - Review/sentiment relationships
   - Demand/hour relationships

5. PYTHON IMPLEMENTATION
   - Imports
   - Configuration
   - Helper functions
   - Dataset generation functions
   - Validation
   - CSV export
   - Main function

6. VALIDATION
   - Row counts
   - Referential integrity
   - Missing-value checks
   - Duplicate ID checks

7. OUTPUT FILES
   - customers.csv
   - restaurants.csv
   - drivers.csv
   - orders.csv
   - deliveries.csv
   - reviews.csv
   - payments.csv

Keep the output organized exactly according to these sections.

