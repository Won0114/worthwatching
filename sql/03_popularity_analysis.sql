-- 1. Top 10 most rated movies
SELECT
    m.movie_id,
    m.title,
    COUNT(r.rating) AS rating_count,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM movies m
LEFT JOIN ratings r
    ON m.movie_id = r.movie_id
GROUP BY m.movie_id, m.title
ORDER BY rating_count DESC, m.movie_id
LIMIT 10;

-- 2. Rating concentration among the top 10% of movies

WITH movie_stats AS (
    SELECT
        m.movie_id,
        COUNT(r.rating) AS rating_count
    FROM movies m
    LEFT JOIN ratings r
        ON m.movie_id = r.movie_id
    GROUP BY m.movie_id
),

ranked_movies AS (
    SELECT
        movie_id,
        rating_count,
        ROW_NUMBER() OVER (
            ORDER BY rating_count DESC, movie_id
        ) AS movie_rank,
        COUNT(*) OVER () AS total_movies,
        SUM(rating_count) OVER () AS total_ratings
    FROM movie_stats
)

SELECT
    COUNT(*) AS top_movie_count,
    SUM(rating_count) AS top_movie_ratings,
    MAX(total_ratings) AS total_ratings,
    ROUND(
        SUM(rating_count) * 100.0 / MAX(total_ratings),
        2
    ) AS rating_share_percentage
FROM ranked_movies
WHERE movie_rank <= CEIL(total_movies * 0.10);