# ============================================================
# UBER EATS OPERATIONAL & CUSTOMER INTELLIGENCE SYSTEM
# DAY 1 - SYNTHETIC DATA GENERATION
# ============================================================

# ============================================================
# 1. IMPORT LIBRARIES
# ============================================================

import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd


# ============================================================
# 2. CONFIGURATION
# ============================================================

# Fixed seed makes the dataset reproducible.
# If we run the script again, we get the same data.
SEED = 42

random.seed(SEED)
np.random.seed(SEED)


# Number of records to generate
N_CUSTOMERS = 1000
N_RESTAURANTS = 150
N_DRIVERS = 200
N_ORDERS = 5000


# Output directory
# This automatically points to:
# uber-eats-ml-capstone/data/raw/

OUTPUT_DIR = os.path.join(
    os.path.dirname(
        os.path.dirname(__file__)
    ),
    "data",
    "raw"
)

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


# ============================================================
# 3. CONSTANT VALUES
# ============================================================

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

LOYALTY_TIERS = [
    "Bronze",
    "Silver",
    "Gold",
    "Platinum"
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

PRICE_RANGES = [
    "Budget",
    "Mid-range",
    "Premium"
]

VEHICLE_TYPES = [
    "Bike",
    "Scooter",
    "Car"
]

WEATHER_CONDITIONS = [
    "Clear",
    "Cloudy",
    "Rain",
    "Storm",
    "Fog"
]

TRAFFIC_CONDITIONS = [
    "Low",
    "Medium",
    "High",
    "Severe"
]

PAYMENT_METHODS = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Cash"
]

ORDER_STATUSES = [
    "Completed",
    "Cancelled",
    "Delayed"
]


# ============================================================
# 4. HELPER FUNCTION
# ============================================================

def random_datetime(
    start_date,
    end_date
):
    """
    Generate a random datetime between two dates.
    """

    total_seconds = int(
        (
            end_date - start_date
        ).total_seconds()
    )

    random_seconds = random.randint(
        0,
        total_seconds
    )

    return (
        start_date
        + timedelta(
            seconds=random_seconds
        )
    )


# ============================================================
# 5. GENERATE CUSTOMERS
# ============================================================

def generate_customers():

    customers = []

    start_date = datetime(
        2025,
        1,
        1
    )

    end_date = datetime(
        2026,
        1,
        1
    )

    for i in range(
        1,
        N_CUSTOMERS + 1
    ):

        customer = {

            "customer_id":
                f"C{i:05d}",

            "age":
                random.randint(
                    18,
                    60
                ),

            "gender":
                random.choice(
                    GENDERS
                ),

            "city":
                random.choice(
                    CITIES
                ),

            "signup_date":
                random_datetime(
                    start_date,
                    end_date
                ).date(),

            "loyalty_tier":
                random.choices(
                    LOYALTY_TIERS,
                    weights=[
                        45,
                        30,
                        20,
                        5
                    ],
                    k=1
                )[0]
        }

        customers.append(
            customer
        )

    return pd.DataFrame(
        customers
    )


# ============================================================
# 6. GENERATE RESTAURANTS
# ============================================================

def generate_restaurants():

    restaurants = []

    for i in range(
        1,
        N_RESTAURANTS + 1
    ):

        restaurant = {

            "restaurant_id":
                f"R{i:05d}",

            "restaurant_name":
                f"Restaurant_{i:03d}",

            "category":
                random.choice(
                    RESTAURANT_CATEGORIES
                ),

            "city":
                random.choice(
                    CITIES
                ),

            "avg_rating":
                round(
                    np.clip(
                        np.random.normal(
                            4.1,
                            0.4
                        ),
                        2.5,
                        5.0
                    ),
                    1
                ),

            "price_range":
                random.choice(
                    PRICE_RANGES
                ),

            "num_reviews":
                random.randint(
                    20,
                    5000
                ),

            "avg_prep_time_min":
                random.randint(
                    10,
                    40
                )
        }

        restaurants.append(
            restaurant
        )

    return pd.DataFrame(
        restaurants
    )


# ============================================================
# 7. GENERATE DRIVERS
# ============================================================

def generate_drivers():

    drivers = []

    for i in range(
        1,
        N_DRIVERS + 1
    ):

        driver = {

            "driver_id":
                f"D{i:05d}",

            "driver_name":
                f"Driver_{i:03d}",

            "vehicle_type":
                random.choice(
                    VEHICLE_TYPES
                ),

            "rating":
                round(
                    np.clip(
                        np.random.normal(
                            4.2,
                            0.35
                        ),
                        2.5,
                        5.0
                    ),
                    1
                ),

            "years_active":
                random.randint(
                    0,
                    8
                ),

            "city":
                random.choice(
                    CITIES
                )
        }

        drivers.append(
            driver
        )

    return pd.DataFrame(
        drivers
    )


# ============================================================
# 8. GENERATE ORDERS
# ============================================================

def generate_orders(
    customers,
    restaurants
):

    orders = []

    start_date = datetime(
        2026,
        1,
        1
    )

    end_date = datetime(
        2026,
        4,
        1
    )

    for i in range(
        1,
        N_ORDERS + 1
    ):

        customer = customers.sample(
            n=1
        ).iloc[0]

        restaurant = restaurants.sample(
            n=1
        ).iloc[0]

        order_timestamp = random_datetime(
            start_date,
            end_date
        )

        # Generate realistic order amount
        order_amount = round(
            np.clip(
                np.random.gamma(
                    shape=4,
                    scale=150
                ),
                100,
                3000
            ),
            2
        )

        # More orders during lunch and dinner
        hour = order_timestamp.hour

        if 12 <= hour <= 14:

            peak_probability = 0.70

        elif 19 <= hour <= 22:

            peak_probability = 0.80

        else:

            peak_probability = 0.35

        # Generate order status
        random_number = random.random()

        if random_number < 0.05:

            order_status = "Cancelled"

        elif random_number < 0.10:

            order_status = "Delayed"

        else:

            order_status = "Completed"

        order = {

            "order_id":
                f"O{i:06d}",

            "customer_id":
                customer[
                    "customer_id"
                ],

            "restaurant_id":
                restaurant[
                    "restaurant_id"
                ],

            "order_timestamp":
                order_timestamp,

            "order_amount":
                order_amount,

            "number_of_items":
                random.randint(
                    1,
                    8
                ),

            "order_status":
                order_status
        }

        orders.append(
            order
        )

    return pd.DataFrame(
        orders
    )


# ============================================================
# 9. GENERATE DELIVERIES
# ============================================================

def generate_deliveries(
    orders,
    restaurants
):

    deliveries = []

    delivery_number = 1

    for _, order in orders.iterrows():

        # Cancelled orders don't require delivery.
        if order["order_status"] == "Cancelled":
            continue

        restaurant = restaurants[
            restaurants["restaurant_id"]
            == order["restaurant_id"]
        ].iloc[0]

        # Delivery distance
        distance = round(
            np.random.uniform(
                1,
                15
            ),
            2
        )

        # Restaurant preparation time
        preparation_time = int(
            restaurant[
                "avg_prep_time_min"
            ]
        )

        # Random weather
        weather = random.choice(
            WEATHER_CONDITIONS
        )

        # Random traffic
        traffic = random.choice(
            TRAFFIC_CONDITIONS
        )

        # ----------------------------------------------------
        # Calculate delivery time
        # ----------------------------------------------------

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

        elif traffic == "Severe":

            delivery_time += 30

        # Weather effect
        if weather == "Cloudy":

            delivery_time += 3

        elif weather == "Rain":

            delivery_time += 10

        elif weather == "Storm":

            delivery_time += 20

        elif weather == "Fog":

            delivery_time += 12

        # Delayed orders take additional time
        if order["order_status"] == "Delayed":

            delivery_time += 15

        # Add realistic random noise
        delivery_time += np.random.normal(
            0,
            5
        )

        delivery_time = round(
            max(
                delivery_time,
                10
            ),
            2
        )

        delivery = {

            "delivery_id":
                f"DLY{delivery_number:06d}",

            "order_id":
                order[
                    "order_id"
                ],

            "driver_id":
                f"D{random.randint(1, N_DRIVERS):05d}",

            "delivery_distance_km":
                distance,

            "preparation_time_minutes":
                preparation_time,

            "delivery_time_minutes":
                delivery_time,

            "weather":
                weather,

            "traffic_condition":
                traffic
        }

        deliveries.append(
            delivery
        )

        delivery_number += 1

    return pd.DataFrame(
        deliveries
    )


# ============================================================
# 10. GENERATE REVIEWS
# ============================================================

POSITIVE_REVIEWS = [

    "Food arrived hot and fresh.",
    "Amazing food and very fast delivery.",
    "Great experience and friendly service.",
    "Excellent service and tasty food.",
    "Very happy with my order.",
    "The food was delicious and delivery was quick.",
    "Everything was perfect."

]

NEUTRAL_REVIEWS = [

    "Food was okay.",
    "Average experience.",
    "The food was decent.",
    "Delivery was acceptable.",
    "Nothing special about the order.",
    "The experience was normal.",
    "Food quality was average."

]

NEGATIVE_REVIEWS = [

    "Food arrived late and cold.",
    "Very poor delivery experience.",
    "Order was delayed.",
    "Food quality was disappointing.",
    "Delivery took too long.",
    "The food was cold when it arrived.",
    "Very disappointed with the service."

]


def generate_review_text(
    rating
):
    """
    Generate review text based on rating.

    Rating 4-5 -> Positive
    Rating 3   -> Neutral
    Rating 1-2 -> Negative
    """

    if rating >= 4:

        return random.choice(
            POSITIVE_REVIEWS
        )

    elif rating == 3:

        return random.choice(
            NEUTRAL_REVIEWS
        )

    else:

        return random.choice(
            NEGATIVE_REVIEWS
        )


def generate_reviews(
    orders
):

    reviews = []

    review_number = 1

    for _, order in orders.iterrows():

        # Only some customers leave reviews.
        if random.random() > 0.70:

            continue

        # Cancelled orders don't receive normal reviews.
        if order["order_status"] == "Cancelled":

            continue

        # Rating distribution
        rating = random.choices(
            [1, 2, 3, 4, 5],
            weights=[
                5,
                8,
                12,
                30,
                45
            ],
            k=1
        )[0]

        review = {

            "review_id":
                f"REV{review_number:06d}",

            "order_id":
                order[
                    "order_id"
                ],

            "customer_id":
                order[
                    "customer_id"
                ],

            "rating":
                rating,

            "review_text":
                generate_review_text(
                    rating
                ),

            "review_timestamp":
                pd.to_datetime(
                    order[
                        "order_timestamp"
                    ]
                )
                + timedelta(
                    hours=random.randint(
                        1,
                        48
                    )
                )
        }

        reviews.append(
            review
        )

        review_number += 1

    return pd.DataFrame(
        reviews
    )


# ============================================================
# 11. GENERATE PAYMENTS
# ============================================================

def generate_payments(
    orders,
    deliveries
):

    payments = []

    delivery_lookup = deliveries.set_index(
        "order_id"
    )["delivery_time_minutes"].to_dict()

    payment_number = 1

    for _, order in orders.iterrows():

        order_amount = order[
            "order_amount"
        ]

        # Base tip percentage
        base_tip_percentage = np.random.uniform(
            0.03,
            0.15
        )

        tip_amount = (
            order_amount
            * base_tip_percentage
        )

        # Long delivery can reduce tip
        delivery_time = delivery_lookup.get(
            order["order_id"],
            0
        )

        if delivery_time > 60:

            tip_amount *= 0.80

        tip_amount = round(
            max(
                tip_amount,
                0
            ),
            2
        )

        total_amount = round(
            order_amount
            + tip_amount,
            2
        )

        if order["order_status"] == "Cancelled":

            payment_status = "Refunded"

        else:

            payment_status = "Completed"

        payment = {

            "payment_id":
                f"P{payment_number:06d}",

            "order_id":
                order[
                    "order_id"
                ],

            "payment_method":
                random.choice(
                    PAYMENT_METHODS
                ),

            "order_amount":
                order_amount,

            "tip_amount":
                tip_amount,

            "total_amount":
                total_amount,

            "payment_status":
                payment_status
        }

        payments.append(
            payment
        )

        payment_number += 1

    return pd.DataFrame(
        payments
    )


# ============================================================
# 12. VALIDATE DATA
# ============================================================

def validate_data(
    customers,
    restaurants,
    drivers,
    orders,
    deliveries,
    reviews,
    payments
):

    print()
    print("=" * 60)
    print("DATA VALIDATION")
    print("=" * 60)

    # --------------------------------------------------------
    # Duplicate ID checks
    # --------------------------------------------------------

    print(
        "Duplicate customer IDs:",
        customers["customer_id"].duplicated().sum()
    )

    print(
        "Duplicate restaurant IDs:",
        restaurants["restaurant_id"].duplicated().sum()
    )

    print(
        "Duplicate driver IDs:",
        drivers["driver_id"].duplicated().sum()
    )

    print(
        "Duplicate order IDs:",
        orders["order_id"].duplicated().sum()
    )

    print(
        "Duplicate delivery IDs:",
        deliveries["delivery_id"].duplicated().sum()
    )

    print(
        "Duplicate review IDs:",
        reviews["review_id"].duplicated().sum()
    )

    print(
        "Duplicate payment IDs:",
        payments["payment_id"].duplicated().sum()
    )

    print()

    # --------------------------------------------------------
    # Referential integrity
    # --------------------------------------------------------

    invalid_customer_ids = (
        ~orders["customer_id"].isin(
            customers["customer_id"]
        )
    ).sum()

    invalid_restaurant_ids = (
        ~orders["restaurant_id"].isin(
            restaurants["restaurant_id"]
        )
    ).sum()

    invalid_delivery_orders = (
        ~deliveries["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    invalid_review_orders = (
        ~reviews["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    invalid_payment_orders = (
        ~payments["order_id"].isin(
            orders["order_id"]
        )
    ).sum()

    print(
        "Invalid customer IDs:",
        invalid_customer_ids
    )

    print(
        "Invalid restaurant IDs:",
        invalid_restaurant_ids
    )

    print(
        "Invalid delivery order IDs:",
        invalid_delivery_orders
    )

    print(
        "Invalid review order IDs:",
        invalid_review_orders
    )

    print(
        "Invalid payment order IDs:",
        invalid_payment_orders
    )

    print()

    # --------------------------------------------------------
    # Missing-value checks
    # --------------------------------------------------------

    print(
        "Missing values in customers:",
        customers.isnull().sum().sum()
    )

    print(
        "Missing values in restaurants:",
        restaurants.isnull().sum().sum()
    )

    print(
        "Missing values in drivers:",
        drivers.isnull().sum().sum()
    )

    print(
        "Missing values in orders:",
        orders.isnull().sum().sum()
    )

    print(
        "Missing values in deliveries:",
        deliveries.isnull().sum().sum()
    )

    print(
        "Missing values in reviews:",
        reviews.isnull().sum().sum()
    )

    print(
        "Missing values in payments:",
        payments.isnull().sum().sum()
    )


# ============================================================
# 13. SAVE DATASETS
# ============================================================

def save_datasets(
    customers,
    restaurants,
    drivers,
    orders,
    deliveries,
    reviews,
    payments
):

    customers.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "customers.csv"
        ),
        index=False
    )

    restaurants.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "restaurants.csv"
        ),
        index=False
    )

    drivers.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "drivers.csv"
        ),
        index=False
    )

    orders.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "orders.csv"
        ),
        index=False
    )

    deliveries.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "deliveries.csv"
        ),
        index=False
    )

    reviews.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "reviews.csv"
        ),
        index=False
    )

    payments.to_csv(
        os.path.join(
            OUTPUT_DIR,
            "payments.csv"
        ),
        index=False
    )


# ============================================================
# 14. MAIN FUNCTION
# ============================================================

def main():

    print()
    print("=" * 60)
    print("UBER EATS SYNTHETIC DATA GENERATION")
    print("=" * 60)

    print("\nGenerating customers...")
    customers = generate_customers()

    print("Generating restaurants...")
    restaurants = generate_restaurants()

    print("Generating drivers...")
    drivers = generate_drivers()

    print("Generating orders...")
    orders = generate_orders(
        customers,
        restaurants
    )

    print("Generating deliveries...")
    deliveries = generate_deliveries(
        orders,
        restaurants
    )

    print("Generating reviews...")
    reviews = generate_reviews(
        orders
    )

    print("Generating payments...")
    payments = generate_payments(
        orders,
        deliveries
    )

    # Validate everything
    validate_data(
        customers,
        restaurants,
        drivers,
        orders,
        deliveries,
        reviews,
        payments
    )

    # Save everything
    save_datasets(
        customers,
        restaurants,
        drivers,
        orders,
        deliveries,
        reviews,
        payments
    )

    # --------------------------------------------------------
    # Final summary
    # --------------------------------------------------------

    print()
    print("=" * 60)
    print("DATA GENERATION COMPLETE")
    print("=" * 60)

    print(
        "Customers   :",
        len(customers)
    )

    print(
        "Restaurants :",
        len(restaurants)
    )

    print(
        "Drivers     :",
        len(drivers)
    )

    print(
        "Orders      :",
        len(orders)
    )

    print(
        "Deliveries  :",
        len(deliveries)
    )

    print(
        "Reviews     :",
        len(reviews)
    )

    print(
        "Payments    :",
        len(payments)
    )

    print()
    print(
        "Files saved to:",
        OUTPUT_DIR
    )


# ============================================================
# 15. RUN PROGRAM
# ============================================================

if __name__ == "__main__":
    main()