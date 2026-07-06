from flask import Flask

from .config import Config
from .extensions import db, migrate
from .routes.auth import auth_bp


def create_app():
    # create instance of Flask app
    app = Flask(__name__)

    # load config
    app.config.from_object(Config)

    # initialize extension
    db.init_app(app)

    with app.app_context():
        try:
            with db.engine.connect():
                print("Database connected successfully.")
        except Exception as e:
            print(f"Database connection failed: {e}")
    migrate.init_app(app, db)

    # register blueprints

    app.register_blueprint(auth_bp)

    # register error handlers

    # register middle wares

    return app
