def retry(fn, attempts=3):
    if attempts < 1:
        raise ValueError("attempts must be positive")
    for i in range(attempts):
        try:
            return fn()
        except TimeoutError:
            if i == attempts-1:
                raise
if __name__ == "__main__":
    assert retry(lambda: 42)==42
