from pytest import fixture


def test_sample_numbers_lenght(sample_numbers:list[int]):
    assert len(sample_numbers)==3

def test_sample_numbers_sum(sample_numbers:list[int]):
    assert sum(sample_numbers)==60

def test_dataset_length(sample_dataset):
    assert len(sample_dataset["x"]) == 3

def test_dataset_labels(sample_dataset):
    assert set(sample_dataset["y"]) == {0, 1}