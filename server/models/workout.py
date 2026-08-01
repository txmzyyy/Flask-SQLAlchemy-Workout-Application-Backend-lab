from datetime import datetime

from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy

from server import db


class Workout(db.Model):
    __tablename__ = "workouts"

    __table_args__ = (
        db.CheckConstraint("length(name) > 0", name="check_workout_name_not_blank"),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow)
    notes = db.Column(db.Text, nullable=True)

    # One workout has many workout_exercise "join" rows. Deleting a workout
    # cascades to remove its workout_exercise rows (but never the Exercise
    # records themselves, since exercises are reusable across workouts).
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
    )

    # Convenience read-only view of the exercises attached to this workout.
    exercises = association_proxy("workout_exercises", "exercise")

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Workout name cannot be blank.")
        if len(value) > 100:
            raise ValueError("Workout name must be 100 characters or fewer.")
        return value

    def to_dict(self, include_exercises=True):
        data = {
            "id": self.id,
            "name": self.name,
            "date": self.date.isoformat() if self.date else None,
            "notes": self.notes,
        }
        if include_exercises:
            data["exercises"] = [we.to_dict(include_workout=False) for we in self.workout_exercises]
        return data

    def __repr__(self):
        return f"<Workout {self.id} {self.name}>"
