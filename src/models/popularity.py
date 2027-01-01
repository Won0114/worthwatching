from pathlib import Path
import pandas as pd
from src.data.database import get_connection
import math
import matplotlib.pyplot as plt
import seaborn as sns

# Define project paths
project_root = Path(__file__).resolve().parents[2]
processed_data_dir = project_root / "data" / "processed"


# Load datasets
train = pd.read_csv(processed_data_dir / "train.csv")
validation = pd.read_csv(processed_data_dir / "validation.csv")


# Check datasets
print(train.shape)
print(validation.shape)
print(train.head())

# Calculate movie popularity
movie_popularity = (
    train.groupby("movie_id")
    .size()
    .sort_values(ascending=False, kind="stable")
)

print(movie_popularity.head(10))
print(type(movie_popularity))
print(movie_popularity.shape)

# Extract movie IDs ranked by popularity
popular_movies = movie_popularity.index.tolist()

print(popular_movies[:10])
print(type(popular_movies))

# Create user rating history
user_history = (
    train.groupby("user_id")["movie_id"]
    .agg(set)
    .to_dict()
)

print(type(user_history))
print(len(user_history))
print(user_history.get(670))


# Generate popularity-based recommendations
def recommend_popular(user_id, k=10):
    seen_movies = user_history.get(user_id, set())

    recommendations = []

    for movie in popular_movies:
        if movie not in seen_movies:
            recommendations.append(movie)

        if len(recommendations) == k:
            break

    return recommendations

# Test recommendations
print(recommend_popular(670))
print(recommend_popular(670, k=5))
print(recommend_popular(99999))

# Load movie information
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT movie_id, title
            FROM movies;
        """)

        movie_rows = cur.fetchall()


# Create movie ID to title mapping
movie_titles = dict(movie_rows)

print(movie_titles.get(2858))
print(movie_titles.get(260))

# Display recommended movie titles
recommendations = recommend_popular(670)

for rank, movie_id in enumerate(recommendations, start=1):
    print(rank, movie_id, movie_titles.get(movie_id))

# Select positive ratings
positive_ratings = validation[
    validation["rating"] >= 4
]

print(positive_ratings.shape)
print(positive_ratings.head())

# Create ground truth for each user
ground_truth = (
    positive_ratings.groupby("user_id")["movie_id"]
    .agg(set)
    .to_dict()
)

print("Evaluation users:", len(ground_truth))
print(ground_truth.get(670, set()))

def recall_at_k(recommendations, relevant_items, k=10):
    if not relevant_items:
        return None

    top_k = set(recommendations[:k])

    hits = top_k & relevant_items

    return len(hits) / len(relevant_items)

# Evaluate Recall@10 for all eligible users
recall_scores = []

for user_id, relevant_items in ground_truth.items():
    recommendations = recommend_popular(user_id, k=10)

    score = recall_at_k(recommendations, relevant_items, k=10)

    recall_scores.append(score)


# Calculate average Recall@10
mean_recall = sum(recall_scores) / len(recall_scores)

print("Evaluated users:", len(recall_scores))
print("Recall@10:", round(mean_recall, 4))

def ndcg_at_k(recommendations, relevant_items, k=10):

    if not relevant_items:
        return None

    # Calculate DCG
    dcg = 0

    for rank, movie_id in enumerate(recommendations[:k], start=1):
        if movie_id in relevant_items:
            dcg += 1 / math.log2(rank + 1)

    # Calculate IDCG
    idcg = 0

    for rank in range(1, min(len(relevant_items), k) + 1):
        idcg += 1 / math.log2(rank + 1)

    # Normalize DCG
    return dcg / idcg

# Evaluate NDCG@10
ndcg_scores = []

for user_id, relevant_items in ground_truth.items():

    recommendations = recommend_popular(user_id, k=10)

    score = ndcg_at_k(recommendations, relevant_items, k=10)

    ndcg_scores.append(score)


# Calculate average NDCG@10
mean_ndcg = sum(ndcg_scores) / len(ndcg_scores)

print("Evaluated users:", len(ndcg_scores))
print("NDCG@10:", round(mean_ndcg, 4))

# Calculate Catalog Coverage@10
recommended_movies = set()

for user_id in ground_truth:
    recommendations = recommend_popular(user_id, k=10)

    recommended_movies.update(recommendations)

coverage = len(recommended_movies) / len(popular_movies)

print("Unique recommended movies:", len(recommended_movies))
print("Total candidate movies:", len(popular_movies))
print("Coverage@10:", round(coverage * 100, 2), "%")

# Separate evaluation users into warm and cold users
evaluation_users = set(ground_truth.keys())

train_users = set(user_history.keys())

warm_users = evaluation_users & train_users

cold_users = evaluation_users - train_users

print("Warm users:", len(warm_users))
print("Cold users:", len(cold_users))

# Evaluate recommendation performance by user segment
def evaluate_group(users, k=10):

    recall_scores = []
    ndcg_scores = []
    recommended_movies = set()

    for user_id in users:

        relevant_items = ground_truth[user_id]

        recommendations = recommend_popular(user_id, k)

        recall_scores.append(
            recall_at_k(recommendations, relevant_items, k)
        )

        ndcg_scores.append(
            ndcg_at_k(recommendations, relevant_items, k)
        )

        recommended_movies.update(recommendations)

    return {
        "users": len(users),
        "recall": sum(recall_scores) / len(recall_scores),
        "ndcg": sum(ndcg_scores) / len(ndcg_scores),
        "coverage": len(recommended_movies) / len(popular_movies)
    }

warm_results = evaluate_group(warm_users)
cold_results = evaluate_group(cold_users)

results = pd.DataFrame(
    [warm_results, cold_results],
    index=["Warm Users", "Cold Users"]
)

print(results.round(4))

# Define figures directory
figures_dir = project_root / "reports" / "figures"
figures_dir.mkdir(parents=True, exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")

# Create subplots
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

metrics = ["recall", "ndcg", "coverage"]
titles = ["Recall@10", "NDCG@10", "Catalog Coverage@10"]

colors = ["#4C78A8", "#F58518"]

for ax, metric, title in zip(axes, metrics, titles):

    bars = ax.bar(
        results.index,
        results[metric],
        color=colors
    )

    ax.set_title(title, fontsize=14)
    ax.set_ylim(0, results[metric].max() * 1.25)

    ax.bar_label(bars, fmt="%.4f", padding=4)

fig.suptitle(
    "Popularity Baseline Performance by User Segment",
    fontsize=16
)

plt.tight_layout()

plt.savefig(
    figures_dir / "popularity_baseline_segments.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

# Define results directory
results_dir = project_root / "reports" / "results"
results_dir.mkdir(parents=True, exist_ok=True)


# Calculate overall performance
overall_results = evaluate_group(evaluation_users)


# Create final performance summary
performance_summary = pd.DataFrame(
    [overall_results, warm_results, cold_results],
    index=["Overall", "Warm Users", "Cold Users"]
)

performance_summary.index.name = "segment"

print(performance_summary.round(4))


# Save evaluation results
performance_summary.to_csv(
    results_dir / "popularity_baseline.csv"
)

print("Evaluation results saved successfully.")