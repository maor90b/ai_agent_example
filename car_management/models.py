"""Car data model."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class Car:
    """Represents a car in the management system."""

    make: str
    model: str
    year: int
    color: str
    mileage: float = 0.0
    price: float = 0.0
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])

    # --- helpers -----------------------------------------------------------

    def to_dict(self) -> dict:
        """Serialize the car to a plain dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> Car:
        """Create a Car instance from a dictionary."""
        return cls(**data)

    def summary(self) -> str:
        """Return a one-line human-readable summary."""
        return (
            f"[{self.id}] {self.year} {self.make} {self.model} | "
            f"Color: {self.color} | Mileage: {self.mileage:,.0f} km | "
            f"Price: ${self.price:,.2f}"
        )
