# Day 01–02 — Data Ingestion & Database Foundation

Date: December 17–18, 2026

## Objectives
- Establish a reproducible data ingestion workflow.
- Validate the MovieLens 1M dataset.
- Design a relational database schema in PostgreSQL.

## Completed Tasks
- Automated dataset downloading and ZIP extraction.
- Loaded movie, user, and rating data using Pandas.
- Validated missing values, duplicates, and referential integrity.
- Created PostgreSQL tables with primary keys,
  foreign keys, and rating constraints.

## Key Findings
- 6,040 users and 3,883 movies.
- 1,000,209 rating records.
- 177 movies had no recorded ratings.
- The user-item rating matrix was 95.74% sparse.
- No missing values or duplicate user-movie pairs
  were detected.

## Technical Decisions
- Preserved unrated movies for future cold-start analysis.
- Used a composite primary key for user-movie pairs.
- Stored ZIP codes as strings to preserve leading zeros.
- Preserved Unix timestamps for temporal analysis.

## Next Steps
- Load validated data into PostgreSQL.
- Verify database row counts and relationships.
- Perform exploratory data analysis using SQL.
- Investigate popularity bias and user activity patterns.
