from dataclasses import asdict
from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from database import db
from models.person import Person
from models.dtos import PersonDTO

person_bp = Blueprint("person", __name__, url_prefix="/persons")


def to_dto(person: Person) -> PersonDTO:
    return PersonDTO(id=person.id, name=person.name, email=person.email)


@person_bp.route("/", methods=["POST"])
def create_person():
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return {"error": "name and email are required"}, 400

    person = Person(name=data["name"], email=data["email"])

    try:
        db.session.add(person)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return {"error": "email already exists"}, 409

    dto = to_dto(person)
    return jsonify(dto.__dict__), 201


@person_bp.route("/", methods=["GET"])
def list_persons():
    persons = Person.query.all()

    dtos = [
        asdict(PersonDTO(
            id=p.id,
            name=p.name,
            email=p.email
        ))
        for p in persons
    ]

    return jsonify(dtos), 200


@person_bp.route("/<int:person_id>", methods=["GET"])
def get_person(person_id):
    person = Person.query.get(person_id)
    if not person:
        return {"error": "person not found"}, 404

    return jsonify(asdict(person)), 200


@person_bp.route("/<int:person_id>", methods=["PUT"])
def update_person(person_id):
    person = Person.query.get(person_id)
    if not person:
        return {"error": "person not found"}, 404

    data = request.get_json()
    if not data:
        return {"error": "invalid request body"}, 400

    person.name = data.get("name", person.name)
    person.email = data.get("email", person.email)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return {"error": "email already exists"}, 409

    return jsonify(asdict(person)), 200


@person_bp.route("/<int:person_id>", methods=["DELETE"])
def delete_person(person_id):
    person = Person.query.get(person_id)
    if not person:
        return {"error": "person not found"}, 404

    db.session.delete(person)
    db.session.commit()
    return "", 204
