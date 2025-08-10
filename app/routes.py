from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Movie, Actor, Director, Genre
from app.schemas import MovieRead, ActorRead, DirectorRead, GenreRead
from app.database import get_db
from fastapi import APIRouter

router = APIRouter()


@router.get("/movies/", response_model=List[MovieRead])
def get_movies(
    genre_id: Optional[int] = None,
    actor_id: Optional[int] = None,
    director_id: Optional[int] = None,
    release_year: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Movie)

    if genre_id:
        query = query.filter(Movie.genres.any(Genre.id == genre_id))
    if actor_id:
        query = query.filter(Movie.actors.any(Actor.id == actor_id))
    if director_id:
        query = query.filter(Movie.director_id == director_id)
    if release_year:
        query = query.filter(Movie.release_year == release_year)

    return query.all()


@router.get("/movies/{movie_id}/", response_model=MovieRead)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.get("/actors/", response_model=List[ActorRead])
def get_actors(
    movie_id: Optional[int] = None,
    genre_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Actor)

    if movie_id:
        query = query.filter(Actor.movies.any(Movie.id == movie_id))
    if genre_id:
        query = query.filter(Actor.movies.any(Movie.genres.any(Genre.id == genre_id)))

    return query.all()


@router.get("/actors/{actor_id}/", response_model=ActorRead)
def get_actor(actor_id: int, db: Session = Depends(get_db)):
    actor = db.query(Actor).filter(Actor.id == actor_id).first()
    if not actor:
        raise HTTPException(status_code=404, detail="Actor not found")
    return actor


@router.get("/directors/", response_model=List[DirectorRead])
def get_directors(db: Session = Depends(get_db)):
    return db.query(Director).all()


@router.get("/directors/{director_id}/", response_model=DirectorRead)
def get_director(director_id: int, db: Session = Depends(get_db)):
    director = db.query(Director).filter(Director.id == director_id).first()
    if not director:
        raise HTTPException(status_code=404, detail="Director not found")
    return director


@router.get("/genres/", response_model=List[GenreRead])
def get_genres(db: Session = Depends(get_db)):
    return db.query(Genre).all()

