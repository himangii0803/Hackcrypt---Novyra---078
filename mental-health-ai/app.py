from flask import Flask, render_template
from flask_login import LoginManager
from config import Config
from extensions import db, bcrypt

# -------------------------
# IMPORT BLUEPRINTS
# -------------------------
from auth.routes import auth_bp
from chat.routes import chat_bp
from dashboard.routes import dashboard_bp
from models import User


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # -------------------------
    # INITIALIZE EXTENSIONS
    # -------------------------
    db.init_app(app)
    bcrypt.init_app(app)

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # -------------------------
    # USER LOADER (VERY IMPORTANT)
    # -------------------------
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # -------------------------
    # REGISTER BLUEPRINTS
    # -------------------------
    app.register_blueprint(auth_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(dashboard_bp)

    # -------------------------
    # HOME ROUTE
    # -------------------------
    @app.route("/")
    def home():
        return render_template("home.html")

    # -------------------------
    # CREATE DATABASE TABLES
    # -------------------------
    with app.app_context():
        db.create_all()

    return app


# -------------------------
# RUN APP
# -------------------------
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
