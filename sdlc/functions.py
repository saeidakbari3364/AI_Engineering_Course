def add(a: int, b: int) -> int:
    return a+b


def divide(a: int, b: int) -> int:
    if b == 0:
        raise ZeroDivisionError("second argument cannot be zero")
    return a/b
