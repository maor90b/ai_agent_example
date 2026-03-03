# Car Management System

A simple command-line CRUD application for managing a fleet of cars.

## Features

- **Add** cars with make, model, year, color, mileage, and price
- **List** all cars in the system
- **Search** cars by make, model, or color
- **Update** any car's details
- **Delete** cars by ID
- **Persistent storage** via a local JSON file (`data/cars.json`)

## Project Structure

```
car_management/
├── __init__.py      # Package marker
├── __main__.py      # Allows `python -m car_management`
├── models.py        # Car dataclass
├── manager.py       # CarManager (CRUD + persistence)
└── cli.py           # Interactive CLI
main.py              # Entry point
tests/
└── test_manager.py  # Unit tests
```

## Usage

```bash
# Run the application
python main.py

# Or as a module
python -m car_management
```

## Running Tests

```bash
python -m pytest tests/ -v
```
