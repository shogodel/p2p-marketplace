from functools import wraps
from datetime import datetime, timedelta
from flask import request, jsonify, current_app
import jwt
from models.user import User, UserRole

SECRET_KEY = 'your-secret-key'  # Move to config later

class AuthenticationError(Exception):
    def __init__(self, message, status_code=401):
        self.message = message
        self.status_code = status_code

def encode_auth_token(user_id, token_type='access'):
    try:
        expiration = datetime.utcnow() + timedelta(
            days=7 if token_type == 'refresh' else 1
        )
        payload = {
            'exp': expiration,
            'iat': datetime.utcnow(),
            'sub': user_id,
            'type': token_type
        }
        return jwt.encode(
            payload, 
            current_app.config['SECRET_KEY'], 
            algorithm='HS256'
        )
    except Exception as e:
        raise AuthenticationError(f"Token generation failed: {str(e)}")

def decode_auth_token(token):
    try:
        payload = jwt.decode(
            token,
            current_app.config['SECRET_KEY'],
            algorithms=['HS256']
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise AuthenticationError('Token has expired')
    except jwt.InvalidTokenError:
        raise AuthenticationError('Invalid token')

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'message': 'Token missing'}), 401
        try:
            payload = jwt.decode(token.split(' ')[1], SECRET_KEY, algorithms=['HS256'])
            user = User.query.get(payload['sub'])
            if not user or not user.is_admin():
                return jsonify({'message': 'Admin access required'}), 403
            request.user = user
        except:
            return jsonify({'message': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated

def superadmin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'message': 'Token missing'}), 401
        try:
            payload = jwt.decode(token.split(' ')[1], SECRET_KEY, algorithms=['HS256'])
            user = User.query.get(payload['sub'])
            if not user or not user.is_superadmin():
                return jsonify({'message': 'Superadmin access required'}), 403
            request.user = user
        except:
            return jsonify({'message': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated

def jwt_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'message': 'Token missing'}), 401
        try:
            payload = jwt.decode(token.split(' ')[1], SECRET_KEY, algorithms=['HS256'])
            request.user_id = payload['sub']
        except:
            return jsonify({'message': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated