CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    gender VARCHAR(1) NOT NULL,
    age INTEGER NOT NULL,
    occupation INTEGER NOT NULL,
    zip_code VARCHAR(20) NOT NULL
);

CREATE TABLE movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genres TEXT NOT NULL
);


CREATE TABLE ratings (
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    movie_id INTEGER NOT NULL REFERENCES movies(movie_id),
    rating SMALLINT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    rating_timestamp BIGINT NOT NULL,

    PRIMARY KEY (user_id, movie_id)
);