from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from server import db
from server.models import Exercise
from server.schemas import exercise_schema, exercises_schema

exercises_bp = Blueprint("exercises", __name__, url_prefix="/exercises")


@exercises_bp.get("")
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify([e.to_dict() for e in exercises]), 200


@exercises_bp.post("")
def create_exercise():
    json_data = request.get_json(silent=True) or {}

    try:
        data = exercise_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    exercise = Exercise(
        name=data.get("name"),
        category=data.get("category"),
        equipment_needed=data.get("equipment_needed"),
    )

    try:
        db.session.add(exercise)
        db.session.commit()
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return jsonify({"errors": [str(err)]}), 400

    return jsonify(exercise.to_dict()), 201


@exercises_bp.get("/<int:exercise_id>")
def get_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if exercise is None:
        return jsonify({"error": "Exercise not found."}), 404
    return jsonify(exercise.to_dict(include_workouts=True)), 200


@exercises_bp.delete("/<int:exercise_id>")
def delete_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if exercise is None:
        return jsonify({"error": "Exercise not found."}), 404

    db.session.delete(exercise)
    db.session.commit()
    return jsonify({}), 204
