from marshmallow import fields, validate

from server import ma
from server.models.exercise import Exercise, VALID_CATEGORIES


class ExerciseSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Exercise
        load_instance = False

    id = ma.auto_field(dump_only=True)
    name = ma.auto_field(required=True, validate=validate.Length(min=1, max=100))
    category = fields.String(
        required=True,
        validate=validate.OneOf(sorted(VALID_CATEGORIES)),
    )
    equipment_needed = ma.auto_field(validate=validate.Length(max=100))
