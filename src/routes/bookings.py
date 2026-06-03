from flask import Blueprint, request, jsonify
from models import db, User
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('/', methods=['POST'])
@jwt_required()
def create_booking():
    data = request.get_json()
    user_id = get_jwt_identity()
    
    booking = Booking(
        user_id=user_id,
        service_id=data['service_id'],
        booking_date=datetime.fromisoformat(data['booking_date'])
    )
    
    db.session.add(booking)
    db.session.commit()
    
    return jsonify(booking.to_dict()), 201

@bookings_bp.route('/<int:booking_id>', methods=['GET'])
@jwt_required()  # Added parentheses
def get_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    return jsonify(booking.to_dict())

@bookings_bp.route('/<int:booking_id>', methods=['PUT'])
@jwt_required()  # Added parentheses
def update_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    data = request.get_json()
    for key, value in data.items():
        setattr(booking, key, value)
    db.session.commit()
    return jsonify(booking.to_dict())

@bookings_bp.route('/<int:booking_id>/cancel', methods=['POST'])
@jwt_required()  # Added parentheses
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    booking.status = 'cancelled'
    db.session.commit()
    return jsonify({'message': 'Booking cancelled'})

@bookings_bp.route('/bookings', methods=['GET'])
def get_bookings():
    bookings = Booking.query.all()
    return jsonify([{
        'id': b.id,
        'service_id': b.service_id,
        'user_id': b.user_id,
        'status': b.status.value,
        'scheduled_time': b.scheduled_time.isoformat(),
        'duration': b.duration
    } for b in bookings])