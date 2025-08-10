from typing import List, Optional
from pydantic import BaseModel


# ─────────────── Genre ───────────────
class GenreBase(BaseModel):
    name: str

class GenreCreate(GenreBase):
    pass

class GenreRead(GenreBase):
    id: int
    class Config:
        orm_mode = True


# ─────────────── Actor ───────────────
class ActorBase(BaseModel):
    name: str

class ActorCreate(ActorBase):
    pass

class ActorRead(ActorBase):
    id: int
    class Config:
        orm_mode = True


# ─────────────── Director ───────────────
class DirectorBase(BaseModel):
    name: str

class DirectorCreate(DirectorBase):
    pass

class DirectorRead(DirectorBase):
    id: int
    class Config:
        orm_mode = True


# ─────────────── Movie ───────────────
class MovieBase(BaseModel):
    title: str
    release_year: int

class MovieCreate(MovieBase):
    director_id: int
    genre_ids: List[int]
    actor_ids: List[int]

class MovieUpdate(MovieBase):
    director_id: Optional[int] = None
    genre_ids: Optional[List[int]] = None
    actor_ids: Optional[List[int]] = None

class MovieRead(MovieBase):
    id: int
    director: DirectorRead
    genres: List[GenreRead]
    actors: List[ActorRead]
    class Config:
        orm_mode = True
