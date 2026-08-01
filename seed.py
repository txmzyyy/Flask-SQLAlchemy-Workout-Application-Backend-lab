from server import create_app, db
from server.models import Workout, Exercise, WorkoutExercise

app = create_app()

with app.app_context():
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Exercise.query.delete()
    Workout.query.delete()

    print("Seeding exercises...")
    push_up = Exercise(name="Push Up", category="strength", equipment_needed=None)
    squat = Exercise(name="Squat", category="strength", equipment_needed=None)
    plank = Exercise(name="Plank", category="mobility", equipment_needed=None)
    running = Exercise(name="Running", category="cardio", equipment_needed="Treadmill")
    deadlift = Exercise(name="Deadlift", category="strength", equipment_needed="Barbell")

    exercises = [push_up, squat, plank, running, deadlift]
    db.session.add_all(exercises)
    db.session.commit()

    print("Seeding workouts...")
    leg_day = Workout(name="Leg Day", notes="Focus on lower body strength.")
    full_body = Workout(name="Full Body Blast", notes="Quick full body circuit.")
    cardio_session = Workout(name="Cardio Session", notes="Steady state cardio.")

    workouts = [leg_day, full_body, cardio_session]
    db.session.add_all(workouts)
    db.session.commit()

    print("Linking exercises to workouts...")
    links = [
        WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, sets=4, reps=10),
        WorkoutExercise(workout_id=leg_day.id, exercise_id=deadlift.id, sets=3, reps=8),
        WorkoutExercise(workout_id=full_body.id, exercise_id=push_up.id, sets=3, reps=15),
        WorkoutExercise(workout_id=full_body.id, exercise_id=squat.id, sets=3, reps=12),
        WorkoutExercise(workout_id=full_body.id, exercise_id=plank.id, duration_seconds=60),
        WorkoutExercise(workout_id=cardio_session.id, exercise_id=running.id, duration_seconds=1800),
    ]
    db.session.add_all(links)
    db.session.commit()

    print(f"Done: {Workout.query.count()} workouts, {Exercise.query.count()} exercises, "
          f"{WorkoutExercise.query.count()} workout-exercise links.")
