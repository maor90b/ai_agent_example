"""Unit tests for the CarManager."""

import json
import os
import tempfile

import pytest

from car_management.models import Car
from car_management.manager import CarManager


@pytest.fixture
def tmp_db(tmp_path):
    """Provide a temporary JSON-file path for testing."""
    return str(tmp_path / "test_cars.json")


@pytest.fixture
def manager(tmp_db):
    """Return a CarManager backed by a temp file."""
    return CarManager(db_path=tmp_db)


# -- Model tests -----------------------------------------------------------

class TestCarModel:
    def test_create_car(self):
        car = Car(make="Toyota", model="Camry", year=2022, color="White")
        assert car.make == "Toyota"
        assert car.year == 2022
        assert car.id  # auto-generated

    def test_serialization_roundtrip(self):
        car = Car(make="Honda", model="Civic", year=2021, color="Blue",
                  mileage=15000, price=25000)
        data = car.to_dict()
        restored = Car.from_dict(data)
        assert restored.make == car.make
        assert restored.id == car.id

    def test_summary_format(self):
        car = Car(make="BMW", model="X5", year=2023, color="Black",
                  mileage=5000, price=60000, id="abc123")
        summary = car.summary()
        assert "abc123" in summary
        assert "BMW" in summary


# -- Manager tests ----------------------------------------------------------

class TestCarManager:
    def test_add_and_list(self, manager):
        car = Car(make="Ford", model="Focus", year=2020, color="Red")
        manager.add_car(car)
        assert manager.count == 1
        assert manager.list_cars()[0].make == "Ford"

    def test_get_car(self, manager):
        car = Car(make="Audi", model="A4", year=2019, color="Silver")
        manager.add_car(car)
        found = manager.get_car(car.id)
        assert found is not None
        assert found.model == "A4"

    def test_get_car_not_found(self, manager):
        assert manager.get_car("nonexistent") is None

    def test_update_car(self, manager):
        car = Car(make="Kia", model="Sorento", year=2021, color="Gray")
        manager.add_car(car)
        updated = manager.update_car(car.id, color="White", mileage=1000)
        assert updated is not None
        assert updated.color == "White"
        assert updated.mileage == 1000

    def test_update_car_not_found(self, manager):
        assert manager.update_car("nope", color="Red") is None

    def test_delete_car(self, manager):
        car = Car(make="Mazda", model="CX-5", year=2022, color="Blue")
        manager.add_car(car)
        assert manager.delete_car(car.id) is True
        assert manager.count == 0

    def test_delete_car_not_found(self, manager):
        assert manager.delete_car("nope") is False

    def test_search_cars(self, manager):
        manager.add_car(Car(make="Toyota", model="Camry", year=2022, color="White"))
        manager.add_car(Car(make="Toyota", model="Corolla", year=2021, color="Black"))
        manager.add_car(Car(make="Honda", model="Civic", year=2020, color="Red"))

        results = manager.search_cars("toyota")
        assert len(results) == 2

        results = manager.search_cars("civic")
        assert len(results) == 1

    def test_persistence(self, tmp_db):
        mgr1 = CarManager(db_path=tmp_db)
        mgr1.add_car(Car(make="Tesla", model="Model 3", year=2023, color="White"))

        # New manager instance reads the same file
        mgr2 = CarManager(db_path=tmp_db)
        assert mgr2.count == 1
        assert mgr2.list_cars()[0].make == "Tesla"
