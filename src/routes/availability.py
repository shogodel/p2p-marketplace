from flask import Blueprint, request, jsonify
from services.availability_service import AvailabilityService
from utils.auth import provider_required
from datetime import datetime

availability_bp = Blueprint('availability', __name__)

@availability_bp.route('/schedule', methods=['POST'])
@provider_required
def set_schedule():
    data = request.get_json()
    AvailabilityService.set_availability(
        provider_id=request.user.profile.id,
        schedules=data['schedules']
    )
    return jsonify({'message': 'Schedule updated successfully'})

@availability_bp.route('/slots/<int:provider_id>', methods=['GET'])
def get_available_slots(provider_id):
    date = datetime.strptime(request.args.get('date'), '%Y-%m-%d')
    duration = int(request.args.get('duration', 60))
    slots = AvailabilityService.get_available_slots(provider_id, date, duration)
    return jsonify([slot.isoformat() for slot in slots])