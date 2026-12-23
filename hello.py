def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Привет, {name}!"


if __name__ == "__main__":
    name = input("Как тебя зовут? ")
    print(greet(name))
