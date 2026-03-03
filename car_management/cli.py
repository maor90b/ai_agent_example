"""Interactive command-line interface for the Car Management System."""

from __future__ import annotations

from .manager import CarManager
from .models import Car

MENU = """
========================================
       CAR MANAGEMENT SYSTEM
========================================
  1. Add a car
  2. List all cars
  3. Search cars
  4. Update a car
  5. Delete a car
  6. Exit
========================================
"""


def _input_float(prompt: str, default: float = 0.0) -> float:
    raw = input(prompt).strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        print("  Invalid number, using default.")
        return default


def _input_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("  Please enter a valid integer.")


def _add_car(mgr: CarManager) -> None:
    print("\n-- Add a New Car --")
    make = input("  Make: ").strip()
    model = input("  Model: ").strip()
    year = _input_int("  Year: ")
    color = input("  Color: ").strip()
    mileage = _input_float("  Mileage (km) [0]: ")
    price = _input_float("  Price ($) [0]: ")

    car = mgr.add_car(Car(make=make, model=model, year=year, color=color,
                          mileage=mileage, price=price))
    print(f"\n  Car added successfully!  ID: {car.id}")


def _list_cars(mgr: CarManager) -> None:
    print("\n-- All Cars --")
    cars = mgr.list_cars()
    if not cars:
        print("  No cars in the system.")
        return
    for car in cars:
        print(f"  {car.summary()}")
    print(f"\n  Total: {mgr.count} car(s)")


def _search_cars(mgr: CarManager) -> None:
    print("\n-- Search Cars --")
    query = input("  Search (make / model / color): ").strip()
    results = mgr.search_cars(query)
    if not results:
        print("  No matching cars found.")
        return
    for car in results:
        print(f"  {car.summary()}")
    print(f"\n  Found: {len(results)} car(s)")


def _update_car(mgr: CarManager) -> None:
    print("\n-- Update a Car --")
    car_id = input("  Car ID: ").strip()
    car = mgr.get_car(car_id)
    if car is None:
        print("  Car not found.")
        return

    print(f"  Current: {car.summary()}")
    print("  (Press Enter to keep current value)\n")

    updates: dict = {}
    make = input(f"  Make [{car.make}]: ").strip()
    if make:
        updates["make"] = make
    model = input(f"  Model [{car.model}]: ").strip()
    if model:
        updates["model"] = model
    year_str = input(f"  Year [{car.year}]: ").strip()
    if year_str:
        try:
            updates["year"] = int(year_str)
        except ValueError:
            print("  Invalid year, skipping.")
    color = input(f"  Color [{car.color}]: ").strip()
    if color:
        updates["color"] = color
    mileage_str = input(f"  Mileage [{car.mileage}]: ").strip()
    if mileage_str:
        try:
            updates["mileage"] = float(mileage_str)
        except ValueError:
            print("  Invalid mileage, skipping.")
    price_str = input(f"  Price [{car.price}]: ").strip()
    if price_str:
        try:
            updates["price"] = float(price_str)
        except ValueError:
            print("  Invalid price, skipping.")

    if updates:
        mgr.update_car(car_id, **updates)
        print("  Car updated successfully!")
    else:
        print("  No changes made.")


def _delete_car(mgr: CarManager) -> None:
    print("\n-- Delete a Car --")
    car_id = input("  Car ID: ").strip()
    if mgr.delete_car(car_id):
        print("  Car deleted successfully!")
    else:
        print("  Car not found.")


def run_cli() -> None:
    """Main loop for the CLI application."""
    mgr = CarManager()

    actions = {
        "1": _add_car,
        "2": _list_cars,
        "3": _search_cars,
        "4": _update_car,
        "5": _delete_car,
    }

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("\nGoodbye!\n")
            break

        action = actions.get(choice)
        if action:
            action(mgr)
        else:
            print("  Invalid option. Please try again.")
