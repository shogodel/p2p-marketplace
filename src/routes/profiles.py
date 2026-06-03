from flask import Blueprint, request, jsonify
from models import db
from utils.auth import jwt_required  # Fix import path

profiles_bp = Blueprint('profiles', __name__)

@profiles_bp.route('/profile', methods=['POST'])
@jwt_required
def create_profile():
    data = request.get_json()
    profile = UserProfile(
        user_id=data['user_id'],
        practitioner_type=data['practitioner_type'],
        expertise_level=data['expertise_level'],
        bio=data['bio'],
        traditions=data['traditions'],
        abilities=data['abilities'],
        reading_style=data['reading_style']
    )
    db.session.add(profile)
    db.session.commit()
    return jsonify(profile.to_dict()), 201