from pathlib import Path

import pandas as pd

from src.data.database import get_connection


# Define project paths
project_root = Path(__file__).resolve().parents[2]

processed_data_dir = project_root / "data" / "processed"

processed_data_dir.mkdir(parents=True, exist_ok=True)

# Load ratings from PostgreSQL
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT user_id, movie_id, rating, rating_timestamp
            FROM ratings;
        """)

        rows = cur.fetchall()

# Convert query results into a DataFrame
ratings = pd.DataFrame(
    rows,
    columns=["user_id", "movie_id", "rating", "rating_timestamp"]
)

print(ratings.head())
print(ratings.shape)
print(ratings.dtypes)

# Convert Unix timestamp to datetime
ratings["rated_at"] = pd.to_datetime(
    ratings["rating_timestamp"],
    unit="s",
    utc=True
)

print(ratings.head())
print(ratings.dtypes)

# Check the rating period
print("Earliest rating:", ratings["rated_at"].min())
print("Latest rating:", ratings["rated_at"].max())

# Analyze monthly rating distribution
monthly_ratings = (
    ratings.groupby(
        ratings["rated_at"].dt.strftime("%Y-%m")
    )
    .size()
)

print(monthly_ratings)

# Define temporal split boundaries
validation_start = pd.Timestamp("2000-12-01", tz="UTC")
test_start = pd.Timestamp("2001-01-01", tz="UTC")
future_start = pd.Timestamp("2001-02-01", tz="UTC")

# Create training dataset
train = ratings[ratings["rated_at"] < validation_start]

print(train.shape)

validation = ratings[
    (ratings["rated_at"] >= validation_start) &
    (ratings["rated_at"] < test_start)
]

test = ratings[
    (ratings["rated_at"] >= test_start) &
    (ratings["rated_at"] < future_start)
]

future = ratings[ratings["rated_at"] >= future_start]

# Check dataset dimensions
print("Train:", train.shape)
print("Validation:", validation.shape)
print("Test:", test.shape)
print("Future:", future.shape)

# Check total number of ratings
total_rows = len(train) + len(validation) + len(test) + len(future)

print("Original rows:", len(ratings))
print("Total split rows:", total_rows)
print("Row count match:", total_rows == len(ratings))

# Check temporal boundaries
print("Train latest:", train["rated_at"].max())
print("Validation earliest:", validation["rated_at"].min())

print("Validation latest:", validation["rated_at"].max())
print("Test earliest:", test["rated_at"].min())

print("Test latest:", test["rated_at"].max())
print("Future earliest:", future["rated_at"].min())

# Validate temporal separation
assert train["rated_at"].max() < validation["rated_at"].min()
assert validation["rated_at"].max() < test["rated_at"].min()
assert test["rated_at"].max() < future["rated_at"].min()

assert total_rows == len(ratings)

print("All temporal validation checks passed.")

# Extract unique user IDs
train_users = set(train["user_id"])
validation_users = set(validation["user_id"])
test_users = set(test["user_id"])

print("Train users:", len(train_users))
print("Validation users:", len(validation_users))
print("Test users:", len(test_users))

# Identify cold-start users in validation
cold_validation_users = validation_users - train_users

# Identify warm users in validation
warm_validation_users = validation_users & train_users

# Calculate cold-start percentage
cold_validation_ratio = (
    len(cold_validation_users) / len(validation_users) * 100
)

print("Cold validation users:", len(cold_validation_users))
print("Warm validation users:", len(warm_validation_users))
print("Cold-start ratio:", round(cold_validation_ratio, 2), "%")

# Cold users
cold_test_users = test_users - (train_users | validation_users)

# Warm users
warm_test_users = test_users & (train_users | validation_users)

cold_test_ratio = len(cold_test_users) / len(test_users) * 100

print("Cold test users:", len(cold_test_users))
print("Warm test users:", len(warm_test_users))
print("Cold-start ratio:", round(cold_test_ratio, 2), "%")

# Save processed datasets
train.to_csv(
    processed_data_dir / "train.csv",
    index=False
)

validation.to_csv(
    processed_data_dir / "validation.csv",
    index=False
)

test.to_csv(
    processed_data_dir / "test.csv",
    index=False
)

future.to_csv(
    processed_data_dir / "future.csv",
    index=False
)

print("All datasets saved successfully.")







