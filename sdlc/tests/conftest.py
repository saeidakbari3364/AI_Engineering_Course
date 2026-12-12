from pytest import fixture
from app.main import app
from collections.abc import Iterator
from fastapi.testclient import TestClient


@fixture
def sample_numbers() -> list[int]:
    return [10, 20, 30]


@fixture
def sample_dataset():
    data = {"x": [1, 2, 3], "y": [0, 1, 0]}
    return data


@fixture
def client() -> Iterator[TestClient]:
    with TestClient(app)as testclient:
        yield testclient

@fixture
def db_connection():
    print("Connect to Test DataBase")
    return "Test DB"
