from pytest import fixture

@fixture
def db_connection():
    print("Connect to main database")
    return "Main DB"