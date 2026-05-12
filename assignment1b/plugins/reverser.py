"""Reverses a string."""

NAME = "reverser"
DESCRIPTION = "Reverses any text the user enters."


def run() -> None:
    text = input("Enter text to reverse: ")
    print(text[::-1])
