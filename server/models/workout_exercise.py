from sqlalchemy.orm import validates

from server import db


class WorkoutExercise(db.Model):
    """Association object linking a Workout to an Exercise.

    This isn't a plain many-to-many table because each pairing needs its
    own attributes (sets, reps, duration) describing how that exercise was
    performed within that particular workout.
    """

    __tablename__ = "workout_exercises"

    __table_args__ = (
        db.CheckConstraint("sets IS NULL OR sets > 0", name="check_sets_positive"),
        db.CheckConstraint("reps IS NULL OR reps > 0", name="check_reps_positive"),
        db.CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="check_duration_nonnegative",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)

    sets = db.Column(db.Integer, nullable=True)
    reps = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    @validates("sets")
    def validate_sets(self, key, value):
        if value is not None and value <= 0:
            raise ValueError("Sets must be a positive integer.")
        return value

    @validates("reps")
    def validate_reps(self, key, value):
        if value is not None and value <= 0:
            raise ValueError("Reps must be a positive integer.")
        return value

    @validates("duration_seconds")
    def validate_duration(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Duration must be zero or a positive number of seconds.")
        return value

    def to_dict(self, include_workout=True, include_exercise=True):
        data = {
            "id": self.id,
            "sets": self.sets,
            "reps": self.reps,
            "duration_seconds": self.duration_seconds,
        }
        if include_exercise:
            data["exercise"] = self.exercise.to_dict()
        if include_workout:
            data["workout_id"] = self.workout_id
        return data

    def __repr__(self):
        return f"<WorkoutExercise workout={self.workout_id} exercise={self.exercise_id}>"
