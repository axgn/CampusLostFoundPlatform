import logging

from flask import Flask

from .config import Config
from .extensions import db, mail, migrate
from .routes.auth import auth_bp
from .routes.user import user_bp

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def create_app():
    # create instance of Flask app
    app = Flask(__name__)

    # load config
    app.config.from_object(Config)

    app.logger.info("Configuration loaded successfully.")
    app.logger.info(f"Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    app.logger.info(f"Secret Key: {app.config['SECRET_KEY']}")

    # initialize extension
    db.init_app(app)

    with app.app_context():
        try:
            with db.engine.connect():
                app.logger.info("Database connected successfully.")
        except Exception as e:
            app.logger.error(f"Database connection failed: {e}")
    migrate.init_app(app, db)

    mail.init_app(app)

    # register blueprints

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)

    # register error handlers

    # register middle wares

    return app
