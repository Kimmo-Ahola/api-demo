from faker import Faker
from decimal import Decimal
import random

from models.person import Person
from models.fruit import Fruit

fake = Faker()


def seed_persons(db, n=10):
    """Create n random persons"""
    persons = []
    for _ in range(n):
        person = Person(name=fake.name(), email=fake.unique.email())
        persons.append(person)
        db.session.add(person)
    db.session.commit()
    print(f"Added {n} persons.")


def seed_fruits(db, n=10):
    """Create n random fruits"""
    fruit_names = [
        "Apple",
        "Banana",
        "Orange",
        "Mango",
        "Grapes",
        "Pineapple",
        "Strawberry",
        "Blueberry",
        "Watermelon",
        "Peach",
    ]
    for _ in range(n):
        fruit = Fruit(
            name=random.choice(fruit_names),
            price=Decimal(f"{random.uniform(0.5, 20):.2f}"),
        )
        db.session.add(fruit)
    db.session.commit()
    print(f"Added {n} fruits.")
