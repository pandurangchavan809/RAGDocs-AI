from flask import Flask
from flask_cors import CORS
from sqlalchemy.exc import OperationalError

from .config import Config
from .errors import register_error_handlers
from .extensions import db, jwt
from .routes import register_blueprints
from .services.demo_service import create_demo_tables


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": app.config["CORS_ORIGINS"],
                "allow_headers": ["Authorization", "Content-Type"],
                "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
            }
        },
    )

    db.init_app(app)
    jwt.init_app(app)

    register_error_handlers(app)
    register_blueprints(app)

    with app.app_context():
        create_demo_tables()
        try:
            db.create_all(bind_key=None)
        except OperationalError as exc:
            # Keep serving the demo account. Other accounts get a 503 until it is back.
            app.logger.warning("Main database unavailable: %s", exc.orig)

    return app
