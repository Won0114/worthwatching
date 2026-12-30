-- 1. Dataset overview
SELECT
    COUNT(*) AS total_ratings,
    COUNT(DISTINCT user_id) AS unique_users,
    COUNT(DISTINCT movie_id) AS unique_movies,
    ROUND(AVG(rating), 2) AS avg_rating,
    MIN(rating) AS min_rating,
    MAX(rating) AS max_rating
FROM ratings;


-- 2. Rating distribution
SELECT
    rating,
    COUNT(*) AS rating_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM ratings
GROUP BY rating
ORDER BY rating;


-- 3. Movies without ratings
SELECT
    COUNT(*) AS unrated_movies
FROM movies m
LEFT JOIN ratings r
ON m.movie_id = r.movie_id
WHERE r.movie_id IS NULL;


-- 4. Users without ratings
SELECT
    COUNT(*) AS inactive_users
FROM users u
LEFT JOIN ratings r
ON u.user_id = r.user_id
WHERE r.user_id IS NULL;


-- 5. Duplicate user-movie pairs
SELECT
    user_id,
    movie_id,
    COUNT(*) AS duplicate_count
FROM ratings
GROUP BY user_id, movie_id
HAVING COUNT(*) > 1;