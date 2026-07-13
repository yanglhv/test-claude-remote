def greet(name: str) -> str:
    return f"hello, {name}"


def farewell(name: str) -> str:
    return f"bye, {name}"


if __name__ == "__main__":
    print(greet("world"))
    print(farewell("world"))
