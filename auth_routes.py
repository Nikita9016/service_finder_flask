from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from models import db, User, ServiceProvider
import os

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    print("Received Data:", data)    
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    location = data.get("location")
    if email == "admin@example.com":
        role = "admin"
    else:
        role = data.get("role")

    hashed_password = generate_password_hash(password)
    user = User(name=name, email=email, password=hashed_password, role=role, location=location)
    db.session.add(user)
    db.session.commit()

    if role == "provider":
        service_type = data.get("service_type")
        phone = data.get("phone")
        experience = data.get("experience")

         
        id_file = request.files.get("id_proof")
        file_path = None
        if id_file:
            os.makedirs("uploads", exist_ok=True)
            file_path = os.path.join("uploads", id_file.filename)
            id_file.save(file_path)

        provider = ServiceProvider(user_id=user.id, service_type=service_type, phone=phone,
                                   experience=experience, id_proof=file_path)
        db.session.add(provider)
        db.session.commit()

    return jsonify({"message": "Registration successful"})

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password, password):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(identity={"id": user.id, "role": user.role})
    return jsonify({"token": token, "role": user.role})
