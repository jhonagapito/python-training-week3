"""Greets the user by name."""

NAME = "greeter"
DESCRIPTION = "Greets the user by name."


def run() -> None:
    name = input("What's your name? ").strip() or "stranger"
    print(f"Hello, {name}!")
