"""Adds, subtracts, multiplies, or divides two numbers."""

NAME = "calculator"
DESCRIPTION = "Performs a basic arithmetic operation on two numbers."

_OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else float("nan"),
}


def run() -> None:
    try:
        a = float(input("First number: "))
        op = input("Operator (+, -, *, /): ").strip()
        b = float(input("Second number: "))
    except ValueError:
        print("Invalid number.")
        return

    fn = _OPS.get(op)
    if fn is None:
        print(f"Unknown operator: {op}")
        return
    print(f"{a} {op} {b} = {fn(a, b)}")
