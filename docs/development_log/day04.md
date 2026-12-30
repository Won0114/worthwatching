# Day 04 - Exploratory Data Analysis and Popularity Bias

## Objective

Explore rating patterns, movie popularity, and user activity
to identify potential challenges in building a personalized
recommendation system.

## Implementation

- Validated data integrity using PostgreSQL.
- Joined ratings, movies, and users using Pandas.
- Analyzed the distribution of movie ratings.
- Visualized the long-tail distribution of movie popularity.
- Calculated the Gini coefficient and plotted the Lorenz curve.
- Analyzed user activity and rating concentration.

## Results

| Metric | Value |
| --- | ---: |
| Total ratings | 1,000,209 |
| Total users | 6,040 |
| Total movies | 3,883 |
| Unrated movies | 177 |
| Average rating | 3.58 |
| Movie rating count Gini coefficient | 0.6503 |
| Top 10% movies' rating share | 45.75% |
| Top 10% users' rating share | 38.09% |
| Mean ratings per user | 165.60 |
| Median ratings per user | 96 |

## Visualizations

### Rating Distribution

![Rating Distribution](../../reports/figures/rating_distribution.png)

### Movie Popularity

![Long Tail](../../reports/figures/long_tail_distribution.png)

### Lorenz Curve

![Lorenz Curve](../../reports/figures/lorenz_curve.png)

### User Activity

![User Activity](../../reports/figures/user_activity_distribution.png)

## Key Findings

- Movie ratings are concentrated among a relatively small
  number of popular movies.
- User activity follows a right-skewed distribution.
- Highly active users contribute a disproportionate share
  of all ratings.
- Popularity-based recommendations may limit the discovery
  of less popular movies.

## Limitations

Rating counts reflect observed interactions and cannot
directly establish exposure bias or viewing behavior.

## Next Steps

- Implement a chronological train-validation-test split.
- Build a popularity-based recommendation baseline.
- Evaluate recommendations using Recall@10, NDCG@10,
  and catalog coverage.
- Compare recommendation performance across user
  activity segments.