from pathlib import Path
import pandas as pd

# Define project root
project_root = Path(__file__).resolve().parents[2]

# Define data directory
data_dir = project_root / "data" / "raw" / "ml-1m"

# Define file paths
movies_path = data_dir / "movies.dat"
ratings_path = data_dir / "ratings.dat"
users_path = data_dir / "users.dat"

# Check file paths
print(movies_path)
print(ratings_path)
print(users_path)


# Check if files exist
print(movies_path.exists())
print(ratings_path.exists())
print(users_path.exists())


# Load movies dataset
movies = pd.read_csv(
    movies_path,
    sep="::",
    engine="python",
    header=None,
    names=["movie_id", "title", "genres"],
    encoding="latin-1"
)

print(movies.head())


# Load ratings dataset
ratings = pd.read_csv(
    ratings_path,
    sep="::",
    engine="python",
    header=None,
    names=["user_id", "movie_id", "rating", "timestamp"],
    encoding="latin-1"
)

# Load users dataset
users = pd.read_csv(
    users_path,
    sep="::",
    engine="python",
    header=None,
    names=["user_id", "gender", "age", "occupation", "zip_code"],
    encoding="latin-1",
    dtype={"zip_code": str}
)

# Check datasets
print(ratings.head())
print(users.head())

print(movies.shape)
print(ratings.shape)
print(users.shape)


# Check dataset information
movies.info()
ratings.info()
users.info()


# Check missing values
print(movies.isna().sum())
print(ratings.isna().sum())
print(users.isna().sum())


print(movies.duplicated().sum())
print(ratings.duplicated().sum())
print(users.duplicated().sum())


# Check unique values
print(users["user_id"].nunique())
print(movies["movie_id"].nunique())

print(ratings["user_id"].nunique())
print(ratings["movie_id"].nunique())

print(users["age"].unique())
print(ratings["rating"].value_counts())


# Movies without ratings
unrated_movies = movies[
    ~movies["movie_id"].isin(ratings["movie_id"])
]

print(unrated_movies.shape)
print(unrated_movies.head(10))


# Ratings with unknown movie IDs
invalid_movies = ratings[
    ~ratings["movie_id"].isin(movies["movie_id"])
]

print(invalid_movies.shape)

# Ratings with unknown user IDs
invalid_users = ratings[
    ~ratings["user_id"].isin(users["user_id"])
]

print(invalid_users.shape)



# Check rating validity
print(ratings["rating"].between(1, 5).all())

# Check invalid rating count
print((~ratings["rating"].between(1, 5)).sum())

# Check user ID uniqueness
print(users["user_id"].is_unique)

# Check movie ID uniqueness
print(movies["movie_id"].is_unique)

# Check duplicate user-movie pairs
print(ratings.duplicated(subset=["user_id", "movie_id"]).sum())





