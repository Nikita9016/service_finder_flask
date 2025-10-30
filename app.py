from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from config import Config
from models import db
from auth_routes import auth_bp
from provider_routes import provider_bp
from booking_routes import booking_bp
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate = Migrate(app, db)
    jwt = JWTManager(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(provider_bp, url_prefix="/provider")
    app.register_blueprint(booking_bp, url_prefix="/booking")

    @app.route("/")
    def home():
        return jsonify({"message": "Service Finder API running"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
