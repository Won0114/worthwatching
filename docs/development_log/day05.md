# Day 05 - Temporal Data Splitting and Cold Start Analysis

## Objective

Build a chronological evaluation framework that prevents
future information from leaking into model training.

## Implementation

- Converted Unix timestamps into UTC datetime values.
- Analyzed monthly rating distributions.
- Implemented a global chronological split.
- Validated temporal boundaries and total row counts.
- Identified cold-start and existing users.

## Dataset Split

| Dataset | Period | Ratings |
| --- | --- | ---: |
| Train | Through Nov 2000 | 791,270 |
| Validation | Dec 2000 | 113,487 |
| Test | Jan 2001 | 18,004 |
| Future | Feb 2001 onward | 77,448 |

## Cold Start Analysis

| Metric | Validation | Test |
| --- | ---: | ---: |
| Total users | 1,241 | 543 |
| Warm users | 572 | 543 |
| Cold users | 669 | 0 |
| Cold-start ratio | 53.91% | 0% |

## Key Findings

- Rating activity was heavily concentrated in 2000.
- Validation and test periods exhibited substantially
  different user compositions.
- The high cold-start ratio in validation motivated
  separate evaluation by user segment.

## Limitations

The January test set contains no new users and therefore
cannot independently assess cold-start performance.

## Next Steps

- Implement a popularity-based recommendation baseline.
- Develop ranking evaluation metrics.