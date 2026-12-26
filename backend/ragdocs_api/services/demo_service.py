from ..extensions import DEMO_USER_ID, db

DEMO_EMAIL = "user@email.com"
DEMO_PASSWORD = "User@1234"
DEMO_USER = {"id": DEMO_USER_ID, "name": "Demo User", "email": DEMO_EMAIL}


def is_demo_login(email, password):
    return email == DEMO_EMAIL and password == DEMO_PASSWORD


def create_demo_tables():
    db.metadata.create_all(db.engines["demo"])
