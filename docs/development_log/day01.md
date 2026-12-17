# Day 01 - Project Foundation

## Objectives

- Define the business problem and project goals.
- Understand the fundamentals of recommendation systems.
- Design the initial machine learning architecture.
- Set up the Python development environment and Git repository.

## What I Learned

- The difference between rating prediction and Top-K recommendation.
- How candidate retrieval and ranking work together.
- How embeddings represent users and movies as numerical vectors.
- The relationship between embedding dimensions, model capacity,
  memory usage, and computational cost.
- How Git tracks changes and why virtual environments are important.

## Technical Decisions

### 1. Two-Stage Recommendation System

Scoring every movie with a complex model can be computationally
expensive. I chose a two-stage architecture to reduce the number
of candidates before applying a more complex ranking model.

### 2. Evaluation Metrics

I chose Recall@K and NDCG@K as the primary evaluation metrics
because the goal is to recommend relevant movies and place them
near the top of the recommendation list.

### 3. Missing Ratings

I decided to keep missing ratings as unobserved interactions.
A missing rating does not necessarily mean that a user dislikes
a movie. Replacing missing ratings with zeros could introduce bias.

### 4. Viewer Satisfaction

I decided to analyze satisfaction across the early, middle,
and late stages of a series.

A single average rating may hide important changes in the
viewing experience. I also plan to consider remaining watch
time when evaluating whether a series is worth continuing.

## Challenges

- Understanding the difference between a movie ID and an embedding.
- Calculating the number of trainable embedding parameters.
- Balancing recommendation quality and computational efficiency.
- Distinguishing viewing completion from actual satisfaction.

## Next Steps

- Download and explore the MovieLens 1M dataset.
- Examine the structure of user, movie, and rating data.
- Perform exploratory data analysis.
- Build a popularity-based baseline model.