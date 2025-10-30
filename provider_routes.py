from flask import Blueprint, request, jsonify
from models import db, ServiceProvider,User
from flask_jwt_extended import jwt_required, get_jwt_identity

provider_bp = Blueprint("provider", __name__)

@provider_bp.route("/list", methods=["GET"])
def list_providers():
    service_type = request.args.get("service_type")
    location = request.args.get("location")

    query = ServiceProvider.query.join(User).filter(ServiceProvider.verified == True)
    if service_type:
        query = query.filter(ServiceProvider.service_type == service_type)
    providers = query.all()

    return jsonify([
        {
            "id": p.id,
            "name": p.user.name,
            "email": p.user.email,
            "service_type": p.service_type,
            "location": p.user.location,
            "phone": p.phone
        } for p in providers
    ])

@provider_bp.route("/verify/<int:provider_id>", methods=["PUT"])
@jwt_required()
def verify_provider(provider_id):
    current_user = get_jwt_identity()
    if current_user["role"] != "admin":
        return jsonify({"error": "Only admin can verify providers"}), 403

    provider = ServiceProvider.query.get(provider_id)
    if not provider:
        return jsonify({"error": "Provider not found"}), 404

    provider.verified = True
    db.session.commit()
    return jsonify({"message": f"Provider {provider.id} verified successfully"})
