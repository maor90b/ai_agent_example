"""Car manager – handles CRUD operations and persistence."""

from __future__ import annotations

import json
import os
from typing import List, Optional

from .models import Car

DEFAULT_DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "cars.json")


class CarManager:
    """Manages a collection of cars with JSON-file persistence."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH) -> None:
        self._db_path = db_path
        self._cars: List[Car] = []
        self._ensure_storage()
        self.load()

    # -- persistence --------------------------------------------------------

    def _ensure_storage(self) -> None:
        """Create the data directory and file if they don't exist."""
        directory = os.path.dirname(self._db_path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        if not os.path.exists(self._db_path):
            with open(self._db_path, "w") as f:
                json.dump([], f)

    def load(self) -> None:
        """Load cars from the JSON file."""
        with open(self._db_path, "r") as f:
            data = json.load(f)
        self._cars = [Car.from_dict(item) for item in data]

    def save(self) -> None:
        """Persist the current car list to the JSON file."""
        with open(self._db_path, "w") as f:
            json.dump([car.to_dict() for car in self._cars], f, indent=2)

    # -- CRUD ---------------------------------------------------------------

    def add_car(self, car: Car) -> Car:
        """Add a new car and persist."""
        self._cars.append(car)
        self.save()
        return car

    def list_cars(self) -> List[Car]:
        """Return all cars."""
        return list(self._cars)

    def get_car(self, car_id: str) -> Optional[Car]:
        """Find a car by its ID."""
        for car in self._cars:
            if car.id == car_id:
                return car
        return None

    def update_car(self, car_id: str, **kwargs) -> Optional[Car]:
        """Update fields of an existing car. Returns the updated car or None."""
        car = self.get_car(car_id)
        if car is None:
            return None
        allowed_fields = {"make", "model", "year", "color", "mileage", "price"}
        for key, value in kwargs.items():
            if key in allowed_fields:
                setattr(car, key, value)
        self.save()
        return car

    def delete_car(self, car_id: str) -> bool:
        """Delete a car by ID. Returns True if deleted, False if not found."""
        car = self.get_car(car_id)
        if car is None:
            return False
        self._cars.remove(car)
        self.save()
        return True

    def search_cars(self, query: str) -> List[Car]:
        """Search cars by make, model, or color (case-insensitive)."""
        query_lower = query.lower()
        return [
            car
            for car in self._cars
            if query_lower in car.make.lower()
            or query_lower in car.model.lower()
            or query_lower in car.color.lower()
        ]

    @property
    def count(self) -> int:
        return len(self._cars)
