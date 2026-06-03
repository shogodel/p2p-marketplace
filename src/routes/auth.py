from flask import Blueprint, request, jsonify, current_app, url_for, redirect
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User, UserRole  # Import directly from user module
from models import db
from datetime import datetime, timedelta
import jwt
from functools import wraps
import re
from services.auth_service import AuthService
from utils.validators import validate_email, validate_password
import logging
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from services.email_service import EmailService
from services.cache_service import cache
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger(__name__)

auth_bp = Blueprint('auth', __name__)

limiter = Limiter(
    key_func=get_remote_address,
    storage_uri="memory://"
)

class AuthError(Exception):
    def __init__(self, message, status_code=401):
        self.message = message
        self.status_code = status_code

def rate_limit(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        # Implement rate limiting logic here
        return f(*args, **kwargs)
    return decorated

"""
All route handlers will be commented out for now
We will add them back as we progress
"""

bp = Blueprint('auth', __name__, url_prefix='/api/auth')
email_service = EmailService()

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Add validation for required fields
    required_fields = ['email', 'password', 'first_name', 'last_name', 'role']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # Create user with all required fields
    user = User(
        email=data['email'],
        first_name=data['first_name'],
        last_name=data['last_name'],
        role=UserRole[data['role'].upper()]
    )
    user.set_password(data['password'])
    user.generate_verification_token()
    
    try:
        db.session.add(user)
        db.session.commit()
        
        # Send verification email
        verification_url = f"{request.host_url.rstrip('/')}/verify-email/{user.verification_token}"
        email_service.send_verification_email(user.email, verification_url)
        
        return jsonify({
            'message': 'Registration successful. Please check your email to verify your account.',
            'user': user.to_dict()
        }), 201
        
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Email already registered'}), 400
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Registration error: {str(e)}")
        return jsonify({'error': 'Registration failed'}), 500

@bp.route('/verify-email/<token>', methods=['GET'])
def verify_email(token):
    """Verify user email with token"""
    try:
        # Find user with matching token
        user = User.query.filter_by(verification_token=token).first()
        
        if not user:
            current_app.logger.warning(f"Invalid verification token attempted: {token}")
            return jsonify({
                'error': 'Invalid or expired verification token'
            }), 400

        # Check if token is expired
        if user.token_expiration and user.token_expiration < datetime.utcnow():
            current_app.logger.warning(f"Expired token used for user: {user.email}")
            return jsonify({
                'error': 'Verification token has expired'
            }), 400

        # Verify user
        user.email_verified = True
        user.verification_token = None
        user.token_expiration = None
        
        db.session.commit()
        
        current_app.logger.info(f"Email verified for user: {user.email}")
        
        # Redirect to frontend verification success page
        return redirect(f"{current_app.config['FRONTEND_URL']}/verification-success")

    except Exception as e:
        current_app.logger.error(f"Email verification failed: {str(e)}")
        db.session.rollback()
        return jsonify({
            'error': 'Email verification failed'
        }), 500

@bp.route('/user/<int:user_id>')
@cache.cached(timeout=300)  # Cache for 5 minutes
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

from models import ProviderProfile, SeekerProfile

@bp.route('/register/provider', methods=['POST'])
def register_provider():
    """Provider registration endpoint"""
    data = request.get_json()
    required_fields = ['email', 'password', 'business_name', 'description', 'phone']
    
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400

    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 400

    # Create provider user
    provider = User(
        email=data['email'],
        role=UserRole.PROVIDER
    )
    provider.set_password(data['password'])
    
    # Create provider profile
    profile = ProviderProfile(
        business_name=data['business_name'],
        description=data['description'],
        phone=data['phone']
    )
    provider.provider_profile = profile
    
    db.session.add(provider)
    db.session.commit()

    return jsonify({'message': 'Provider registration successful'}), 201

@bp.route('/register/seeker', methods=['POST', 'OPTIONS'])
def register_seeker():
    if request.method == 'OPTIONS':
        return '', 200

    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['email', 'password', 'first_name', 'last_name']
        if not all(field in data for field in required_fields):
            return jsonify({'message': 'Missing required fields'}), 400
        
        # Check if user exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': 'Email already registered'}), 400
            
        # Create new user
        user = User(
            email=data['email'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            role='SEEKER'
        )
        user.set_password(data['password'])
        
        # Generate verification token
        user.generate_verification_token()
        
        db.session.add(user)
        db.session.commit()

        # Generate verification URL
        verification_url = f"{request.host_url.rstrip('/')}/verify-email/{user.verification_token}"

        # Send verification email
        try:
            email_service.send_verification_email(user.email, verification_url)
        except Exception as e:
            current_app.logger.error(f"Failed to send verification email: {str(e)}")
            # Don't return error to client, still consider registration successful
        
        return jsonify({
            'message': 'Registration successful. Please check your email to verify your account.',
            'userId': user.id
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f'Registration error: {str(e)}')
        return jsonify({'message': 'Registration failed'}), 500

from flask import current_app, jsonify, request
from services.email_service import email_service

@bp.route('/test-email', methods=['POST'])
def test_email():
    """Test endpoint for Mailtrap email verification"""
    try:
        data = request.get_json()
        test_email = data.get('email', 'test@example.com')
        
        # Generate test verification URL
        verification_url = f"{request.host_url.rstrip('/')}/verify-email/test-token"
        
        # Send actual email through Mailtrap
        email_service.send_verification_email(test_email, verification_url)
        
        return jsonify({
            'message': 'Test email sent successfully',
            'email': test_email,
            'verification_url': verification_url
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Email test error: {str(e)}")
        return jsonify({'error': str(e)}), 500