import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "super-secret-key"

    # SQLite (local, no setup needed)
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "instance", "mental_health_ai.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
