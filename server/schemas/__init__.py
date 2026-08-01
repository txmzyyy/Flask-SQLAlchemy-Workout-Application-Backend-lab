from server.schemas.workout_schema import WorkoutSchema
from server.schemas.exercise_schema import ExerciseSchema
from server.schemas.workout_exercise_schema import WorkoutExerciseSchema

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)

__all__ = [
    "WorkoutSchema",
    "ExerciseSchema",
    "WorkoutExerciseSchema",
    "workout_schema",
    "workouts_schema",
    "exercise_schema",
    "exercises_schema",
    "workout_exercise_schema",
    "workout_exercises_schema",
]
