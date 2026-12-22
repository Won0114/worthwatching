from database import get_connection
from load_data import users, movies, ratings

# Connect to PostgreSQL
conn = get_connection()
cur = conn.cursor()


# Insert users
user_query = """
    INSERT INTO users (user_id, gender, age, occupation, zip_code)
    VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (user_id) DO NOTHING;
"""

user_data = users.itertuples(index=False, name=None)

cur.executemany(user_query, user_data)


# Insert movies
movie_query = """
    INSERT INTO movies (movie_id, title, genres)
    VALUES (%s, %s, %s)
    ON CONFLICT (movie_id) DO NOTHING;
"""

movie_data = movies.itertuples(index=False, name=None)

cur.executemany(movie_query, movie_data)


# Check existing ratings
cur.execute("SELECT COUNT(*) FROM ratings;")
result = cur.fetchone()

# Insert ratings
if result[0] == 0:

    copy_query = """
        COPY ratings (user_id, movie_id, rating, rating_timestamp)
        FROM STDIN
    """

    with cur.copy(copy_query) as copy:
        for row in ratings.itertuples(index=False, name=None):
            copy.write_row(row)

    print("Ratings inserted successfully")

else:
    print("Ratings already exist")



# Save changes
conn.commit()


# Verify users
cur.execute("SELECT COUNT(*) FROM users;")
result = cur.fetchone()

print("Total users:", result[0])


# Verify movies
cur.execute("SELECT COUNT(*) FROM movies;")
result = cur.fetchone()

print("Total movies:", result[0])

# Verify ratings
cur.execute("SELECT COUNT(*) FROM ratings;")
result = cur.fetchone()

print("Total ratings:", result[0])


# Close connection
cur.close()
conn.close()







