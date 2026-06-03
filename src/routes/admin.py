from flask import Blueprint, request, jsonify
from models import db
from models import User, UserRole
from utils.auth import admin_required, superadmin_required
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/dashboard', methods=['GET'])
@admin_required
def get_dashboard():
    stats = {
        'total_users': User.query.count(),
        'total_providers': User.query.filter_by(role=UserRole.PROVIDER).count(),
        'pending_verifications': UserProfile.query.filter_by(verification_status='pending').count()
    }
    return jsonify(stats)

@admin_bp.route('/users', methods=['GET'])
@admin_required
def list_users():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    users = User.query.paginate(page=page, per_page=per_page)
    return jsonify({
        'users': [user.to_dict() for user in users.items],
        'total': users.total,
        'pages': users.pages,
        'current_page': users.page
    })

@admin_bp.route('/users/<int:user_id>', methods=['GET', 'PUT', 'DELETE'])
@admin_required
def manage_user(user_id):
    user = User.query.get_or_404(user_id)
    
    if request.method == 'GET':
        return jsonify(user.to_dict())
        
    if request.method == 'PUT':
        data = request.get_json()
        if 'role' in data and not request.user.is_superadmin:
            return jsonify({'error': 'Only superadmin can change roles'}), 403
        for key, value in data.items():
            setattr(user, key, value)
        db.session.commit()
        return jsonify(user.to_dict())
        
    if request.method == 'DELETE':
        if user.role == UserRole.SUPERADMIN:
            return jsonify({'error': 'Cannot delete superadmin'}), 403
        db.session.delete(user)
        db.session.commit()
        return jsonify({'message': 'User deleted successfully'})

@admin_bp.route('/providers/verify/<int:provider_id>', methods=['POST'])
@admin_required
def verify_provider(provider_id):
    profile = UserProfile.query.get_or_404(provider_id)
    profile.verification_status = 'verified'
    profile.verified_at = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Provider verified successfully'})

@admin_bp.route('/providers/reject/<int:provider_id>', methods=['POST'])
@admin_required
def reject_provider(provider_id):
    data = request.get_json()
    profile = UserProfile.query.get_or_404(provider_id)
    profile.verification_status = 'rejected'
    profile.rejection_reason = data.get('reason', '')
    db.session.commit()
    return jsonify({'message': 'Provider rejected'})

@admin_bp.route('/system/config', methods=['GET', 'PUT'])
@superadmin_required
def manage_system_config():
    if request.method == 'GET':
        return jsonify({
            'maintenance_mode': False,
            'registration_enabled': True,
            'max_file_size': 16 * 1024 * 1024
        })
    
    data = request.get_json()
    # Update system configuration
    return jsonify({'message': 'System configuration updated'})