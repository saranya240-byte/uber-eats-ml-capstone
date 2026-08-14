# ============================================================
# UBER EATS ML CAPSTONE
# DAY 1 - SYNTHETIC DATA GENERATION
# ============================================================

# ------------------------------------------------------------
# 1. IMPORT LIBRARIES
# ------------------------------------------------------------

import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from faker import Faker


# ------------------------------------------------------------
# 2. CONFIGURATION
# ------------------------------------------------------------

# Set random seeds so that the same dataset can be reproduced.
np.random.seed(42)
random.seed(42)

fake = Faker()
Faker.seed(42)

# Number of records
NUM_CUSTOMERS = 3000
NUM_RESTAURANTS = 300
NUM_DRIVERS = 800
NUM_ORDERS = 20000


# ------------------------------------------------------------
# 3. OUTPUT DIRECTORY
# ------------------------------------------------------------

OUTPUT_DIR = "data/raw"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


# ------------------------------------------------------------
# 4. CONSTANT VALUES
# ------------------------------------------------------------

CITIES = [
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Mumbai",
    "Delhi"
]

GENDERS = [
    "Male",
    "Female",
    "Other"
]

RESTAURANT_CATEGORIES = [
    "Indian",
    "Chinese",
    "Biryani",
    "Pizza",
    "Fast Food",
    "Desserts",
    "Healthy"
]

WEATHER = [
    "Clear",
    "Cloudy",
    "Rain"
]

TRAFFIC = [
    "Low",
    "Medium",
    "High"
]

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash"
]

ORDER_STATUS = [
    "Completed",
    "Cancelled"
]


# ------------------------------------------------------------
# 5. HELPER FUNCTION
# ------------------------------------------------------------

def random_date(start_date, end_date):
    """
    Generate a random date between two dates.
    """

    days = (end_date - start_date).days

    return start_date + timedelta(
        days=random.randint(0, days)
    )


# ------------------------------------------------------------
# 6. GENERATE CUSTOMERS
# ------------------------------------------------------------

def generate_customers():

    customers = []

    start_date = datetime(2025, 1, 1)
    end_date = datetime(2026, 1, 1)

    for i in range(1, NUM_CUSTOMERS + 1):

        customer = {

            "customer_id": f"C{i:05d}",

            "age": random.randint(
                18,
                60
            ),

            "gender": random.choice(
                GENDERS
            ),

            "city": random.choice(
                CITIES
            ),

            "signup_date": random_date(
                start_date,
                end_date
            ).date()
        }

        customers.append(customer)

    return pd.DataFrame(customers)


# ------------------------------------------------------------
# 7. GENERATE RESTAURANTS
# ------------------------------------------------------------

def generate_restaurants():

    restaurants = []

    for i in range(1, NUM_RESTAURANTS + 1):

        restaurant = {

            "restaurant_id": f"R{i:05d}",

            "restaurant_name": fake.company(),

            "city": random.choice(
                CITIES
            ),

            "restaurant_category": random.choice(
                RESTAURANT_CATEGORIES
            ),

            "restaurant_rating": round(
                np.clip(
                    np.random.normal(
                        4.0,
                        0.5
                    ),
                    2.5,
                    5.0
                ),
                1
            ),

            "avg_preparation_time": random.randint(
                10,
                40
            )
        }

        restaurants.append(restaurant)

    return pd.DataFrame(restaurants)


# ------------------------------------------------------------
# 8. GENERATE DRIVERS
# ------------------------------------------------------------

def generate_drivers():

    drivers = []

    for i in range(1, NUM_DRIVERS + 1):

        driver = {

            "driver_id": f"D{i:05d}",

            "age": random.randint(
                21,
                55
            ),

            "gender": random.choice(
                GENDERS
            ),

            "city": random.choice(
                CITIES
            ),

            "experience_years": random.randint(
                0,
                10
            )
        }

        drivers.append(driver)

    return pd.DataFrame(drivers)


# ------------------------------------------------------------
# 9. GENERATE ORDERS
# ------------------------------------------------------------

def generate_orders(
    customers,
    restaurants
):

    orders = []

    start_datetime = datetime(
        2026,
        1,
        1
    )

    for i in range(1, NUM_ORDERS + 1):

        customer = customers.sample(
            1
        ).iloc[0]

        restaurant = restaurants.sample(
            1
        ).iloc[0]

        # Generate a random timestamp
        order_timestamp = (
            start_datetime
            + timedelta(
                days=random.randint(
                    0,
                    89
                ),
                hours=random.randint(
                    0,
                    23
                ),
                minutes=random.randint(
                    0,
                    59
                )
            )
        )

        order = {

            "order_id": f"O{i:06d}",

            "customer_id": customer[
                "customer_id"
            ],

            "restaurant_id": restaurant[
                "restaurant_id"
            ],

            "order_timestamp": order_timestamp,

            "order_amount": round(
                np.random.gamma(
                    shape=4,
                    scale=150
                ),
                2
            ),

            "number_of_items": random.randint(
                1,
                8
            ),

            "order_status": np.random.choice(
                ORDER_STATUS,
                p=[0.92, 0.08]
            )
        }

        orders.append(order)

    return pd.DataFrame(orders)


# ------------------------------------------------------------
# 10. GENERATE DELIVERIES
# ------------------------------------------------------------

def generate_deliveries(
    orders,
    restaurants
):

    deliveries = []

    for _, order in orders.iterrows():

        # Only completed orders are delivered.
        if order["order_status"] == "Cancelled":
            continue

        restaurant = restaurants[
            restaurants["restaurant_id"]
            == order["restaurant_id"]
        ].iloc[0]

        distance = round(
            np.random.uniform(
                1,
                15
            ),
            2
        )

        preparation_time = restaurant[
            "avg_preparation_time"
        ]

        weather = random.choice(
            WEATHER
        )

        traffic = random.choice(
            TRAFFIC
        )

        # Base delivery time
        delivery_time = (
            10
            + distance * 3
            + preparation_time
        )

        # Traffic effect
        if traffic == "Medium":
            delivery_time += 8

        elif traffic == "High":
            delivery_time += 18

        # Weather effect
        if weather == "Rain":
            delivery_time += 10

        elif weather == "Cloudy":
            delivery_time += 3

        # Add realistic random noise
        delivery_time += np.random.normal(
            0,
            4
        )

        delivery_time = round(
            max(
                delivery_time,
                10
            ),
            2
        )

        delivery = {

            "delivery_id": f"DLY{len(deliveries)+1:06d}",

            "order_id": order[
                "order_id"
            ],

            "driver_id": f"D{random.randint(1, NUM_DRIVERS):05d}",

            "delivery_distance_km": distance,

            "preparation_time_minutes": preparation_time,

            "delivery_time_minutes": delivery_time,

            "weather": weather,

            "traffic_condition": traffic
        }

        deliveries.append(delivery)

    return pd.DataFrame(deliveries)


# ------------------------------------------------------------
# 11. GENERATE PAYMENTS
# ------------------------------------------------------------

def generate_payments(orders):

    payments = []

    for _, order in orders.iterrows():

        # Tip percentage generally increases with order value.
        tip_percentage = np.random.uniform(
            0.02,
            0.15
        )

        tip_amount = round(
            order["order_amount"]
            * tip_percentage,
            2
        )

        payment = {

            "payment_id": f"P{len(payments)+1:06d}",

            "order_id": order[
                "order_id"
            ],

            "payment_method": random.choice(
                PAYMENT_METHODS
            ),

            "order_amount": order[
                "order_amount"
            ],

            "tip_amount": tip_amount,

            "payment_status": (
                "Completed"
                if order["order_status"]
                == "Completed"
                else "Refunded"
            )
        }

        payments.append(payment)

    return pd.DataFrame(payments)


# ------------------------------------------------------------
# 12. GENERATE REVIEWS
# ------------------------------------------------------------

def generate_reviews(orders):

    positive_reviews = [
        "Amazing food and very fast delivery",
        "Great experience and friendly delivery",
        "Food arrived hot and fresh",
        "Excellent service",
        "Very happy with the order"
    ]

    neutral_reviews = [
        "Food was okay",
        "Average experience",
        "Delivery was acceptable",
        "Nothing special",
        "The food was decent"
    ]

    negative_reviews = [
        "Food arrived late and cold",
        "Very poor delivery experience",
        "Order was delayed",
        "Food quality was disappointing",
        "Delivery took too long"
    ]

    reviews = []

    for _, order in orders.iterrows():

        # Not every order receives a review.
        if random.random() > 0.75:
            continue

        rating = np.random.choice(
            [1, 2, 3, 4, 5],
            p=[
                0.05,
                0.08,
                0.12,
                0.30,
                0.45
            ]
        )

        if rating >= 4:

            review_text = random.choice(
                positive_reviews
            )

        elif rating == 3:

            review_text = random.choice(
                neutral_reviews
            )

        else:

            review_text = random.choice(
                negative_reviews
            )

        review = {

            "review_id": f"REV{len(reviews)+1:06d}",

            "order_id": order[
                "order_id"
            ],

            "customer_id": order[
                "customer_id"
            ],

            "rating": rating,

            "review_text": review_text,

            "review_timestamp": (
                order["order_timestamp"]
                + timedelta(
                    hours=random.randint(
                        1,
                        48
                    )
                )
            )
        }

        reviews.append(review)

    return pd.DataFrame(reviews)


# ------------------------------------------------------------
# 13. VALIDATE RELATIONSHIPS
# ------------------------------------------------------------

def validate_data(
    customers,
    restaurants,
    orders,
    deliveries,
    drivers,
    reviews,
    payments
):

    print("\n========== DATA VALIDATION ==========")

    # Check customer IDs in orders
    invalid_customers = (
        ~orders["customer_id"].isin(
            customers["customer_id"]
        )
    ).sum()

    print(
        "Invalid customer IDs:",
        invalid_customers
    )

    # Check restaurant IDs
    invalid_restaurants = (
        ~orders["restaurant_id"].isin(
            restaurants["restaurant_id"]
        )
    ).sum()

    print(
        "Invalid restaurant IDs:",
        invalid_restaurants
    )

    # Check order IDs in deliveries
    invalid_delivery_orders = (
        ~deliveries["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    print(
        "Invalid delivery order IDs:",
        invalid_delivery_orders
    )

    # Check order IDs in payments
    invalid_payment_orders = (
        ~payments["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    print(
        "Invalid payment order IDs:",
        invalid_payment_orders
    )

    # Check order IDs in reviews
    invalid_review_orders = (
        ~reviews["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    print(
        "Invalid review order IDs:",
        invalid_review_orders
    )


# ------------------------------------------------------------
# 14. MAIN FUNCTION
# ------------------------------------------------------------

def main():

    print("Generating Uber Eats synthetic data...")

    # Generate master entities
    customers = generate_customers()

    restaurants = generate_restaurants()

    drivers = generate_drivers()

    # Generate transactions
    orders = generate_orders(
        customers,
        restaurants
    )

    deliveries = generate_deliveries(
        orders,
        restaurants
    )

    payments = generate_payments(
        orders
    )

    reviews = generate_reviews(
        orders
    )

    # Validate relationships
    validate_data(
        customers,
        restaurants,
        orders,
        deliveries,
        drivers,
        reviews,
        payments
    )

    # Save datasets
    customers.to_csv(
        f"{OUTPUT_DIR}/customers.csv",
        index=False
    )

    restaurants.to_csv(
        f"{OUTPUT_DIR}/restaurants.csv",
        index=False
    )

    orders.to_csv(
        f"{OUTPUT_DIR}/orders.csv",
        index=False
    )

    deliveries.to_csv(
        f"{OUTPUT_DIR}/deliveries.csv",
        index=False
    )

    drivers.to_csv(
        f"{OUTPUT_DIR}/drivers.csv",
        index=False
    )

    reviews.to_csv(
        f"{OUTPUT_DIR}/reviews.csv",
        index=False
    )

    payments.to_csv(
        f"{OUTPUT_DIR}/payments.csv",
        index=False
    )

    print("\n========== DATA GENERATION COMPLETE ==========")

    print(
        "Customers:",
        len(customers)
    )

    print(
        "Restaurants:",
        len(restaurants)
    )

    print(
        "Drivers:",
        len(drivers)
    )

    print(
        "Orders:",
        len(orders)
    )

    print(
        "Deliveries:",
        len(deliveries)
    )

    print(
        "Reviews:",
        len(reviews)
    )

    print(
        "Payments:",
        len(payments)
    )


# ------------------------------------------------------------
# 15. RUN PROGRAM
# ------------------------------------------------------------

if __name__ == "__main__":
    main()