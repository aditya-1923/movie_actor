from app.database import SessionLocal, init_db
from app.models import Movie, Actor, Director, Genre

# Initialize DB and session
init_db()
db = SessionLocal()

# Clear old data
db.query(Movie).delete()
db.query(Actor).delete()
db.query(Director).delete()
db.query(Genre).delete()
db.commit()

# Create Genres
genre_action = Genre(name="Action")
genre_drama = Genre(name="Drama")
genre_comedy = Genre(name="Comedy")
genre_sci_fi = Genre(name="Sci-Fi")

db.add_all([genre_action, genre_drama, genre_comedy, genre_sci_fi])
db.commit()

# Create Directors
director_nolan = Director(name="Christopher Nolan")
director_spielberg = Director(name="Steven Spielberg")
director_villeneuve = Director(name="Denis Villeneuve")

db.add_all([director_nolan, director_spielberg, director_villeneuve])
db.commit()

# Create Actors
actor_dicaprio = Actor(name="Leonardo DiCaprio")
actor_hardy = Actor(name="Tom Hardy")
actor_washington = Actor(name="Denzel Washington")
actor_ford = Actor(name="Harrison Ford")
actor_gosling = Actor(name="Ryan Gosling")

db.add_all([actor_dicaprio, actor_hardy, actor_washington, actor_ford, actor_gosling])
db.commit()

# Create Movies
movie_inception = Movie(
    title="Inception",
    release_year=2010,
    director=director_nolan
)
movie_inception.genres = [genre_action, genre_sci_fi]
movie_inception.actors = [actor_dicaprio, actor_hardy]

movie_tenet = Movie(
    title="Tenet",
    release_year=2020,
    director=director_nolan
)
movie_tenet.genres = [genre_action, genre_sci_fi]
movie_tenet.actors = [actor_washington, actor_hardy]

movie_blade_runner = Movie(
    title="Blade Runner 2049",
    release_year=2017,
    director=director_villeneuve
)
movie_blade_runner.genres = [genre_action, genre_sci_fi, genre_drama]
movie_blade_runner.actors = [actor_ford, actor_gosling]

db.add_all([movie_inception, movie_tenet, movie_blade_runner])
db.commit()

print("✅ Database seeded with dummy data!")

db.close()
