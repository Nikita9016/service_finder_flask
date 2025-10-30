from flask import Blueprint, request, jsonify
from models import db, Booking

booking_bp = Blueprint("booking", __name__)

@booking_bp.route("/create", methods=["POST"])
def create_booking():
    data = request.get_json()
    booking = Booking(customer_id=data["customer_id"], provider_id=data["provider_id"])
    db.session.add(booking)
    db.session.commit()
    return jsonify({"message": "Booking created successfully"})

@booking_bp.route("/mybookings/<int:user_id>", methods=["GET"])
def my_bookings(user_id):
    bookings = Booking.query.filter_by(customer_id=user_id).all()
    return jsonify([{"id": b.id, "provider_id": b.provider_id, "status": b.status} for b in bookings])
