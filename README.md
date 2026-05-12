# Python Week 3

## Setup

Install dependencies using uv:

```bash
uv sync
```

## Running Tests

Run the GradeTracker tests (assignment1) using pytest with uv:

```bash
# Run all tests
uv run pytest assignment1/test_assignment1.py

# Run with verbose output
uv run pytest assignment1/test_assignment1.py -v

# Run a specific test class
uv run pytest assignment1/test_assignment1.py::TestAddStudent -v

# Run a specific test
uv run pytest assignment1/test_assignment1.py::TestAddStudent::test_add_single_student -v
```

## Running the Plugin App (assignment1b)

Run the plugin CLI app using uv:

```bash
# Interactive menu mode
uv run python assignment1b/main.py

# List available plugins
uv run python assignment1b/main.py list

# Run a specific plugin by name
uv run python assignment1b/main.py run calculator
uv run python assignment1b/main.py run greeter
uv run python assignment1b/main.py run reverser
```
