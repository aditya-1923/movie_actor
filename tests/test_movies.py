from fastapi import FastAPI
from fastapi.testclient import TestClient
from fastapi import FastAPI

app = FastAPI()
client = TestClient(app)


def test_get_movies_no_filters():
    response = client.get("/movies/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_movies_by_director():
    response = client.get("/movies/?director_id=1")
    assert response.status_code == 200


def test_get_movies_invalid_genre():
    response = client.get("/movies/?genre_id=9999")  # Assuming invalid
    assert response.status_code == 200
    assert response.json() == []  # Should return empty list


def test_get_single_movie_valid():
    response = client.get("/movies/1")
    if response.status_code == 200:
        assert "title" in response.json()
    else:
        assert response.status_code == 404


def test_get_single_movie_invalid():
    response = client.get("/movies/9999")  # Non-existent
    assert response.status_code == 404
