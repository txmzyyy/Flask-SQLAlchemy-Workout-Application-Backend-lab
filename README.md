# Workout Tracker API

A Flask + SQLAlchemy + Marshmallow backend for a workout tracking application
used by personal trainers. Trainers can create workouts, maintain a reusable
library of exercises, and attach exercises to workouts with the sets, reps,
or duration performed.

## Description

- **Workout**: a named training session (e.g. "Leg Day") with a date and notes.
- **Exercise**: a reusable exercise (e.g. "Squat") with a category and optional
  equipment. The same exercise can be added to many workouts.
- **WorkoutExercise**: the join record connecting a `Workout` to an `Exercise`,
  storing how it was performed that time (`sets`, `reps`, `duration_seconds`).

### Relationships
- `Workout` **has many** `WorkoutExercise` (cascades on delete)
- `Exercise` **has many** `WorkoutExercise` (cascades on delete)
- `Workout` **has many** `Exercise` **through** `WorkoutExercise` (many-to-many)

### Validations implemented

| Layer | Examples |
|---|---|
| **Table constraints** | `CheckConstraint` on `sets > 0`, `reps > 0`, `duration_seconds >= 0`; `unique=True` on `Exercise.name`; `nullable=False` on required columns |
| **Model validations (`@validates`)** | Blank-name checks on `Workout`/`Exercise`; category must be in an allowed set; positive `sets`/`reps`/non-negative `duration_seconds` |
| **Schema validations (Marshmallow)** | `Length` on names/notes, `Range` on `sets`/`reps`/`duration_seconds`, `OneOf` on `category`, `required` fields |

## Installation

```bash
pipenv install
pipenv shell

export FLASK_APP=app.py

flask db init        # only needed the very first time
flask db migrate -m "Initial migration"
flask db upgrade

python seed.py        # populate starter data
```

## Running the app

```bash
flask run --port 5555
```

The API will be available at `http://127.0.0.1:5555`.

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/workouts` | List all workouts, each with its attached exercises. |
| `POST` | `/workouts` | Create a workout. Body: `{ "name": str, "notes": str (optional) }` |
| `GET` | `/workouts/<id>` | Get a single workout with its exercises. |
| `DELETE` | `/workouts/<id>` | Delete a workout (also removes its workout-exercise links). |
| `POST` | `/workouts/<id>/exercises` | Attach an existing exercise to a workout. Body: `{ "exercise_id": int, "sets": int (optional), "reps": int (optional), "duration_seconds": int (optional) }` |
| `GET` | `/exercises` | List all exercises. |
| `POST` | `/exercises` | Create an exercise. Body: `{ "name": str, "category": "strength"\|"cardio"\|"mobility"\|"balance", "equipment_needed": str (optional) }` |
| `GET` | `/exercises/<id>` | Get a single exercise along with the workouts that use it. |
| `DELETE` | `/exercises/<id>` | Delete an exercise (also removes its workout-exercise links). |

All error responses return JSON in the shape `{ "error": "..." }` (not found)
or `{ "errors": { ... } }` (validation failures), with an appropriate HTTP
status code (`400`, `404`).

## Project structure

```
workout-backend/
├── app.py                   
├── seed.py             
├── Pipfile
├── server/
│   ├── __init__.py        
│   ├── config.py           
│   ├── models/
│   │   ├── workout.py
│   │   ├── exercise.py
│   │   └── workout_exercise.py
│   ├── schemas/
│   │   ├── workout_schema.py
│   │   ├── exercise_schema.py
│   │   └── workout_exercise_schema.py
│   └── routes/
│       ├── workouts.py
│       └── exercises.py
└── migrations/             
```