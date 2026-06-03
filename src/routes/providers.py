from flask import Blueprint, request, jsonify
from models import db
from models import User, UserRole
from utils.auth import jwt_required
from datetime import datetime

providers_bp = Blueprint('providers', __name__)

@providers_bp.route('/profile', methods=['GET', 'POST', 'PUT'])
@jwt_required
def manage_profile():
    if request.method == 'GET':
        profile = UserProfile.query.filter_by(user_id=request.user_id).first()
        return jsonify(profile.to_dict() if profile else {})
    
    if request.method == 'POST':
        data = request.get_json()
        profile = UserProfile(
            user_id=request.user_id,
            profile_picture=data.get('profile_picture'),
            profile_video=data.get('profile_video'),
            description=data.get('description'),
            languages=data.get('languages', []),
            location=data.get('location'),
            timezone=data.get('timezone'),
            social_links=data.get('social_links', {}),
            pricing_type=data.get('pricing_type', 'session'),
            rate=data.get('rate'),
            currency=data.get('currency', 'USD')
        )
        db.session.add(profile)
        db.session.commit()
        return jsonify(profile.to_dict()), 201
    
    if request.method == 'PUT':
        profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
        data = request.get_json()
        for key, value in data.items():
            setattr(profile, key, value)
        db.session.commit()
        return jsonify(profile.to_dict())

@providers_bp.route('/services', methods=['GET', 'POST'])
@jwt_required
def manage_services():
    if request.method == 'GET':
        profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
        return jsonify([service.to_dict() for service in profile.services])
    
    if request.method == 'POST':
        data = request.get_json()
        profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
        service = Service(
            provider_id=profile.id,
            name=data['name'],
            description=data['description'],
            price=data['price'],
            duration=data.get('duration'),
            is_featured=data.get('is_featured', False)
        )
        db.session.add(service)
        db.session.commit()
        return jsonify(service.to_dict()), 201

@providers_bp.route('/analytics', methods=['GET'])
@jwt_required
def get_analytics():
    profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
    return jsonify({
        'total_sessions': 0,  # Implement actual analytics
        'total_earnings': 0,
        'rating': profile.rating,
        'total_reviews': profile.total_reviews
    })

@providers_bp.route('/marketing', methods=['POST'])
@jwt_required
def configure_marketing():
    data = request.get_json()
    profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
    profile.ad_enabled = data.get('ad_enabled', False)
    profile.ad_budget = data.get('ad_budget', 0)
    db.session.commit()
    return jsonify({'message': 'Marketing settings updated'})

@providers_bp.route('/availability', methods=['PUT'])
@jwt_required
def update_availability():
    data = request.get_json()
    profile = UserProfile.query.filter_by(user_id=request.user_id).first_or_404()
    profile.available_hours = data.get('available_hours', {})
    db.session.commit()
    return jsonify({'message': 'Availability updated'})