from dataclasses import dataclass
from decimal import Decimal


@dataclass
class PersonDTO:
    id: int
    name: str
    email: str


@dataclass
class FruitDTO:
    id: int
    name: str
    price: Decimal
