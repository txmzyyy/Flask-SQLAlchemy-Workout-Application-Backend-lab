import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow

# Extensions are instantiated here (but not bound to an app yet) so that
# models/schemas can import `db` and `ma` without triggering circular imports.
db = SQLAlchemy()
migrate = Migrate()
ma = Marshmallow()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def create_app(config_object="server.config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)

    # Import models so Flask-Migrate can detect them for autogeneration.
    from server.models import workout, exercise, workout_exercise  # noqa: F401

    # Register blueprints.
    from server.routes.workouts import workouts_bp
    from server.routes.exercises import exercises_bp

    app.register_blueprint(workouts_bp)
    app.register_blueprint(exercises_bp)

    @app.route("/")
    def index():
        return {"message": "Workout Tracker API is running."}

    return app
