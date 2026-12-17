# WorthWatching

An end-to-end personalized recommendation system exploring
what to watch and whether a series is worth continuing.

## Motivation

Choosing what to watch can be difficult when streaming
platforms offer thousands of titles.

Even when viewers enjoy the first few episodes of a series,
their satisfaction may decline as the story progresses.
After investing several hours, they may struggle to decide
whether to continue watching or switch to another show.

This project explores how machine learning can support
personalized content discovery and help viewers make
more informed decisions about their time.

## Objectives

- Build a personalized movie recommendation system.
- Compare traditional and deep learning recommendation models.
- Investigate changes in audience ratings across episodes.
- Analyze narrative changes using NLP and text embeddings.
- Evaluate recommendation quality and computational efficiency.
- Deploy an interactive recommendation application.

## Research Questions

1. How much does personalization improve recommendation
   quality over popularity-based recommendations?

2. How does embedding dimensionality affect recommendation
   quality and computational efficiency?

3. Does a two-stage retrieval and ranking architecture
   improve Top-K recommendation performance?

4. How are changes in narrative content associated with
   changes in episode-level audience ratings?

## Planned Architecture

### Stage 1: Candidate Retrieval

- Popularity-based baseline
- Collaborative Filtering
- Matrix Factorization
- Two-Tower Neural Network
- Vector Similarity Search

### Stage 2: Ranking

- User and item feature engineering
- XGBoost ranking model
- Personalized Top-K recommendations

### Viewer Satisfaction Analysis

- Episode-level rating analysis
- Early, middle, and late-stage rating trends
- Semantic similarity and narrative change
- Remaining watch time estimation

## Datasets

| Dataset | Purpose |
|---------|---------|
| MovieLens 1M | Personalized movie recommendations |
| TVmaze | Episode metadata and audience ratings |

## Evaluation Metrics

- Recall@K
- Precision@K
- NDCG@K
- Catalog Coverage
- Inference Latency
- Memory Usage

## Planned Tech Stack

- Python, NumPy, Pandas
- PostgreSQL
- Scikit-learn, PyTorch, XGBoost
- Hugging Face Transformers, FAISS
- FastAPI, Streamlit
- Docker, GitHub Actions

## Development Status

- [x] Problem definition
- [x] Initial project structure
- [ ] Data collection
- [ ] Exploratory data analysis
- [ ] Baseline models
- [ ] Candidate retrieval
- [ ] Ranking model
- [ ] NLP analysis
- [ ] Model evaluation
- [ ] Deployment