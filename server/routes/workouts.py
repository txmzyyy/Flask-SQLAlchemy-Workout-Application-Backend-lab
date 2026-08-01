from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from server import db
from server.models import Workout, Exercise, WorkoutExercise
from server.schemas import (
    workout_schema,
    workouts_schema,
    workout_exercise_schema,
)

workouts_bp = Blueprint("workouts", __name__, url_prefix="/workouts")


@workouts_bp.get("")
def get_workouts():
    workouts = Workout.query.all()
    return jsonify([w.to_dict() for w in workouts]), 200


@workouts_bp.post("")
def create_workout():
    json_data = request.get_json(silent=True) or {}

    try:
        data = workout_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    workout = Workout(
        name=data.get("name"),
        date=data.get("date"),
        notes=data.get("notes"),
    )

    try:
        db.session.add(workout)
        db.session.commit()
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return jsonify({"errors": [str(err)]}), 400

    return jsonify(workout.to_dict()), 201


@workouts_bp.get("/<int:workout_id>")
def get_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found."}), 404
    return jsonify(workout.to_dict()), 200


@workouts_bp.delete("/<int:workout_id>")
def delete_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found."}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({}), 204


@workouts_bp.post("/<int:workout_id>/exercises")
def add_exercise_to_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found."}), 404

    json_data = request.get_json(silent=True) or {}

    try:
        data = workout_exercise_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    exercise = Exercise.query.get(data["exercise_id"])
    if exercise is None:
        return jsonify({"error": "Exercise not found."}), 404

    workout_exercise = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data.get("sets"),
        reps=data.get("reps"),
        duration_seconds=data.get("duration_seconds"),
    )

    try:
        db.session.add(workout_exercise)
        db.session.commit()
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return jsonify({"errors": [str(err)]}), 400

    return jsonify(workout.to_dict()), 201
