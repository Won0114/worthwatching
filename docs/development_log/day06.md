# Day 06 - Popularity-Based Recommendation Baseline

## Objective

Establish a reproducible benchmark for evaluating
personalized recommendation models.

## Implementation

- Ranked movies by historical rating frequency.
- Excluded previously rated movies.
- Generated Top-10 recommendations.
- Defined ratings of 4 or higher as relevant interactions.
- Implemented Recall@10, NDCG@10, and Catalog Coverage@10.
- Evaluated performance across user segments.

## Validation Results

| Segment | Users | Recall@10 | NDCG@10 | Coverage@10 |
| --- | ---: | ---: | ---: | ---: |
| Overall | 1,207 | 0.0588 | 0.2604 | 3.47% |
| Warm Users | 538 | 0.0471 | 0.1294 | 3.47% |
| Cold Users | 669 | 0.0682 | 0.3658 | 0.27% |

## Visualization

![Baseline Performance](../../reports/figures/popularity_baseline_segments.png)

## Key Findings

- Only 127 of 3,662 candidate movies were recommended
  across 12,070 recommendation slots.
- Cold users achieved approximately 45% higher Recall@10
  than warm users.
- All cold users received identical recommendations.
- The baseline exhibited substantial popularity concentration.

## Limitations

- Offline ratings do not capture actual recommendation
  exposure or online engagement.
- Differences between user segments are observational.
- Users without positive validation ratings were excluded.

## Next Steps

- Implement item-based collaborative filtering.
- Compare personalized recommendations against the baseline.
- Investigate the accuracy-coverage trade-off.