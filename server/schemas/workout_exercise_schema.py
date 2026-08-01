from marshmallow import fields, validate

from server import ma
from server.models.workout_exercise import WorkoutExercise


class WorkoutExerciseSchema(ma.SQLAlchemySchema):
    class Meta:
        model = WorkoutExercise
        load_instance = False

    id = ma.auto_field(dump_only=True)
    exercise_id = fields.Integer(required=True)
    sets = fields.Integer(allow_none=True, validate=validate.Range(min=1))
    reps = fields.Integer(allow_none=True, validate=validate.Range(min=1))
    duration_seconds = fields.Integer(allow_none=True, validate=validate.Range(min=0))
