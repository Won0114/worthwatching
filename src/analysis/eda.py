import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Define project paths
project_root = Path(__file__).resolve().parents[2]
figures_dir = project_root / "reports" / "figures"

# Load environment variables
load_dotenv(project_root / ".env")

# Define database connection URL
database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Create database engine
engine = create_engine(database_url)

# Load data from PostgreSQL
movies = pd.read_sql("SELECT * FROM movies", engine)
users = pd.read_sql("SELECT * FROM users", engine)
ratings = pd.read_sql("SELECT * FROM ratings", engine)

# Check dataset dimensions
print("Movies:", movies.shape)
print("Users:", users.shape)
print("Ratings:", ratings.shape)

print(ratings.head())

# Merge ratings with movies
df = ratings.merge(
    movies,
    on="movie_id",
    how="left",
    validate="many_to_one"
)

print(df.head())
print(df.shape)

# Merge with users
df = df.merge(
    users,
    on="user_id",
    how="left",
    validate="many_to_one"
)

# Check merged dataset
print(df.shape)
print(df.head())
print(df.isna().sum())


# Calculate rating distribution
rating_counts = df["rating"].value_counts().sort_index()

print(rating_counts)

# Set visualization style
sns.set_theme(style="whitegrid")

# Create figure
plt.figure(figsize=(10, 6))

# Create bar chart
sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values,
    color="steelblue"
)

# Add title and labels
plt.title("Distribution of Movie Ratings", fontsize=16)
plt.xlabel("Rating")
plt.ylabel("Number of Ratings")

plt.tight_layout()

# Save figure
plt.savefig(
    figures_dir / "rating_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# Display figure
plt.show()

# Calculate rating counts for each movie
movie_popularity = (
    ratings.groupby("movie_id")
    .size()
    .reset_index(name="rating_count")
)

print(movie_popularity.head())
print(movie_popularity.shape)

# Include movies without ratings
movie_popularity = movies.merge(
    movie_popularity,
    on="movie_id",
    how="left",
    validate="one_to_one"
)

# Replace missing counts with zero
movie_popularity["rating_count"] = (
    movie_popularity["rating_count"]
    .fillna(0)
    .astype(int)
)

# Sort movies by popularity
movie_popularity = movie_popularity.sort_values(
    by=["rating_count", "movie_id"],
    ascending=[False, True]
).reset_index(drop=True)

print(movie_popularity.head(10))
print(movie_popularity.tail(5))
print(movie_popularity.shape)

# Create long-tail distribution
plt.figure(figsize=(12, 6))

plt.plot(
    movie_popularity.index + 1,
    movie_popularity["rating_count"],
    color="steelblue",
    linewidth=2
)

# Highlight the top 10%
top_10 = int(np.ceil(len(movie_popularity) * 0.10))

plt.axvline(
    x=top_10,
    color="red",
    linestyle="--",
    label="Top 10% of Movies"
)

plt.title("Long-Tail Distribution of Movie Popularity", fontsize=16)
plt.xlabel("Movie Popularity Rank")
plt.ylabel("Number of Ratings")

plt.legend()
plt.tight_layout()

plt.savefig(
    figures_dir / "long_tail_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Calculate Gini coefficient
rating_counts_array = movie_popularity["rating_count"].to_numpy()

# Sort in ascending order
sorted_counts = np.sort(rating_counts_array)

# Calculate cumulative rating share
cumulative_ratings = np.cumsum(sorted_counts)
cumulative_ratings = cumulative_ratings / cumulative_ratings[-1]

# Include the origin
cumulative_ratings = np.insert(cumulative_ratings, 0, 0)

# Calculate cumulative movie share
cumulative_movies = np.linspace(
    0, 1, len(cumulative_ratings)
)

# Calculate Gini coefficient
gini = 1 - 2 * np.trapezoid(
    cumulative_ratings,
    cumulative_movies
)

print("Gini Coefficient:", round(gini, 4))

# Plot Lorenz curve
plt.figure(figsize=(8, 8))

plt.plot(
    cumulative_movies,
    cumulative_ratings,
    color="steelblue",
    linewidth=2.5,
    label=f"Lorenz Curve (Gini = {gini:.4f})"
)

# Perfect equality line
plt.plot(
    [0, 1],
    [0, 1],
    color="gray",
    linestyle="--",
    label="Perfect Equality"
)

# Highlight inequality area
plt.fill_between(
    cumulative_movies,
    cumulative_ratings,
    cumulative_movies,
    color="steelblue",
    alpha=0.2
)

plt.title("Lorenz Curve of Movie Rating Counts", fontsize=16)
plt.xlabel("Cumulative Share of Movies")
plt.ylabel("Cumulative Share of Ratings")

plt.legend()
plt.tight_layout()

plt.savefig(
    figures_dir / "lorenz_curve.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Calculate user activity
user_activity = (
    ratings.groupby("user_id")
    .size()
    .reset_index(name="rating_count")
)

# Sort by activity
user_activity = user_activity.sort_values(
    by=["rating_count", "user_id"],
    ascending=[False, True]
).reset_index(drop=True)

print(user_activity.head(10))
print(user_activity.shape)

# Descriptive statistics
print(user_activity["rating_count"].describe())

# User activity distribution
plt.figure(figsize=(12, 6))

sns.histplot(
    data=user_activity,
    x="rating_count",
    bins=50,
    color="steelblue"
)

# Calculate mean and median
mean_activity = user_activity["rating_count"].mean()
median_activity = user_activity["rating_count"].median()

# Mean line
plt.axvline(
    mean_activity,
    color="red",
    linestyle="--",
    label=f"Mean: {mean_activity:.2f}"
)

# Median line
plt.axvline(
    median_activity,
    color="green",
    linestyle="--",
    label=f"Median: {median_activity:.0f}"
)

plt.title("Distribution of User Rating Activity", fontsize=16)
plt.xlabel("Number of Ratings per User")
plt.ylabel("Number of Users")

plt.legend()
plt.tight_layout()

plt.savefig(
    figures_dir / "user_activity_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Top 10% most active users
top_users_count = int(np.ceil(len(user_activity) * 0.10))

top_users = user_activity.head(top_users_count)

top_users_ratings = top_users["rating_count"].sum()

total_ratings = user_activity["rating_count"].sum()

activity_share = top_users_ratings / total_ratings * 100

print("Top 10% users:", top_users_count)
print("Total ratings by top users:", top_users_ratings)
print("Rating share:", round(activity_share, 2), "%")



