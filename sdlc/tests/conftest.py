from pytest import fixture

@fixture
def sample_numbers() -> list[int]:
    return [10, 20, 30]

@fixture
def sample_dataset():
    data = {"x": [1, 2, 3], "y": [0, 1, 0]}
    return data
