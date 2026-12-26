from flask import has_request_context
from flask_jwt_extended import JWTManager, get_jwt_identity
from flask_sqlalchemy import SQLAlchemy
from flask_sqlalchemy.session import Session

# Fixed and far above real MySQL ids, so demo files never mix with a real user's.
DEMO_USER_ID = 2_000_000_000


def is_demo_request():
    if not has_request_context():
        return False
    try:
        return get_jwt_identity() == str(DEMO_USER_ID)
    except RuntimeError:
        # Routes without a login, such as register, have no verified token.
        return False


class RoutedSession(Session):
    """Send the demo account's queries to local SQLite and everyone else's to the main DB."""

    def get_bind(self, mapper=None, clause=None, bind=None, **kwargs):
        if bind is None and is_demo_request():
            return db.engines["demo"]
        return super().get_bind(mapper=mapper, clause=clause, bind=bind, **kwargs)


db = SQLAlchemy(session_options={"class_": RoutedSession})
jwt = JWTManager()
