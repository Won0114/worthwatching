# Day 03 - Loading MovieLens 1M into PostgreSQL

## Objective

Load the validated MovieLens data into PostgreSQL and compare the committed row counts with the source DataFrames.

## Implementation

- Connected to PostgreSQL with Psycopg 3 and loaded local credentials from a Git-ignored `.env` file.
- Loaded users and movies first so each rating could reference an existing user and movie.
- Used parameterized `executemany()` calls with `ON CONFLICT DO NOTHING` to skip existing user and movie IDs.
- Streamed ratings with `COPY FROM STDIN`, mapping the source `timestamp` field to `rating_timestamp`.
- Committed the transaction and queried each table with `COUNT(*)`.

## Results

| Table | Source rows | PostgreSQL rows |
| --- | ---: | ---: |
| users | 6,040 | 6,040 |
| movies | 3,883 | 3,883 |
| ratings | 1,000,209 | 1,000,209 |

All three counts matched. Row counts alone do not verify that every field matches the source.

## Limitations

The loader skips ratings whenever the table contains any rows. This works for the initial snapshot but cannot fill gaps in a partially loaded table. Existing user and movie records are also left unchanged.

## Next Steps

- Compare the SQL rating distribution and distinct movie count with the Pandas results.
- Use a left join to check whether 177 catalog movies have no ratings.
- Summarize user activity and movie popularity before building the recommendation baseline.
