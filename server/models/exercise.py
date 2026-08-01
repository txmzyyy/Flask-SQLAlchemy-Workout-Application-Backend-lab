from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy

from server import db

VALID_CATEGORIES = {"strength", "cardio", "mobility", "balance"}


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    # Exercises are reusable across workouts, so names must be unique to
    # avoid duplicate entries like two separate "Push Up" rows.
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.String(100), nullable=True)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan",
    )

    workouts = association_proxy("workout_exercises", "workout")

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be blank.")
        return value

    @validates("category")
    def validate_category(self, key, value):
        if value not in VALID_CATEGORIES:
            raise ValueError(
                f"Category must be one of: {', '.join(sorted(VALID_CATEGORIES))}."
            )
        return value

    def to_dict(self, include_workouts=False):
        data = {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "equipment_needed": self.equipment_needed,
        }
        if include_workouts:
            data["workouts"] = [
                we.workout.to_dict(include_exercises=False) for we in self.workout_exercises
            ]
        return data

    def __repr__(self):
        return f"<Exercise {self.id} {self.name}>"
