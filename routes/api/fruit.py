from dataclasses import asdict
from decimal import Decimal, InvalidOperation
from flask import Blueprint, request, jsonify
from database import db
from models.fruit import Fruit
from models.dtos import FruitDTO

fruit_bp = Blueprint("fruit", __name__, url_prefix="/fruits")


def to_dto(fruit: Fruit) -> FruitDTO:
    return FruitDTO(id=fruit.id, name=fruit.name, price=fruit.price)


@fruit_bp.route("/", methods=["POST"])
def create_fruit():
    data = request.get_json()
    if not data or "name" not in data or "price" not in data:
        return {"error": "name and price are required"}, 400

    try:
        price = Decimal(data["price"])
    except (InvalidOperation, TypeError):
        return {"error": "price must be a valid decimal"}, 400

    fruit = Fruit(name=data["name"], price=price)
    db.session.add(fruit)
    db.session.commit()

    dto = to_dto(fruit)
    return jsonify({**asdict(dto), "price": str(dto.price)}), 201


@fruit_bp.route("/", methods=["GET"])
def list_fruits():
    fruits = Fruit.query.all()
    dtos = [{**asdict(to_dto(f)), "price": str(f.price)} for f in fruits]
    return jsonify(dtos), 200


@fruit_bp.route("/<int:fruit_id>", methods=["GET"])
def get_fruit(fruit_id):
    fruit = Fruit.query.get(fruit_id)
    if not fruit:
        return {"error": "fruit not found"}, 404

    dto = to_dto(fruit)
    return jsonify({**asdict(dto), "price": str(dto.price)}), 200


@fruit_bp.route("/<int:fruit_id>", methods=["PUT"])
def update_fruit(fruit_id):
    fruit = Fruit.query.get(fruit_id)
    if not fruit:
        return {"error": "fruit not found"}, 404

    data = request.get_json()
    if not data:
        return {"error": "invalid request body"}, 400

    if "name" in data:
        fruit.name = data["name"]

    if "price" in data:
        try:
            fruit.price = Decimal(data["price"])
        except (InvalidOperation, TypeError):
            return {"error": "price must be a valid decimal"}, 400

    db.session.commit()

    dto = to_dto(fruit)
    return jsonify({**asdict(dto), "price": str(dto.price)}), 200


@fruit_bp.route("/<int:fruit_id>", methods=["DELETE"])
def delete_fruit(fruit_id):
    fruit = Fruit.query.get(fruit_id)
    if not fruit:
        return {"error": "fruit not found"}, 404

    db.session.delete(fruit)
    db.session.commit()
    return "", 204
