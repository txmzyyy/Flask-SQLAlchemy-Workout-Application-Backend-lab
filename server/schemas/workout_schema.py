from marshmallow import validate

from server import ma
from server.models.workout import Workout


class WorkoutSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Workout
        load_instance = False

    id = ma.auto_field(dump_only=True)
    name = ma.auto_field(required=True, validate=validate.Length(min=1, max=100))
    date = ma.auto_field()
    notes = ma.auto_field(validate=validate.Length(max=1000))
