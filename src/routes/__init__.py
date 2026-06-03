"""Routes package"""

from flask import Blueprint, request, jsonify, current_app
from models.user import db, User
from werkzeug.security import generate_password_hash, check_password_hash
from utils import encode_auth_token, decode_auth_token
from functools import wraps
from datetime import datetime

main = Blueprint('main', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        print(f"DEBUG - Raw token: {token}")
        
        if not token:
            return jsonify({'message': 'Token is missing!'}), 403
            
        try:
            user_id = decode_auth_token(token)
            print(f"DEBUG - Decoded user_id: {user_id}")
            
            if isinstance(user_id, str):
                return jsonify({'message': user_id}), 403
                
            current_user = User.query.get(user_id)
            print(f"DEBUG - Found user: {current_user}")
            
            if not current_user:
                return jsonify({'message': 'User not found!'}), 403
                
            return f(user_id, *args, **kwargs)
        except Exception as e:
            print(f"ERROR - Token validation failed: {str(e)}")
            return jsonify({'message': 'Token is invalid!'}), 403
    return decorated

@main.route('/')
def index():
    return jsonify({'message': 'Welcome to the p2p marketplace!'})

@main.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists!'}), 400
    hashed_password = generate_password_hash(data['password'], method='pbkdf2:sha256')
    new_user = User(username=data['username'], email=data['email'], password=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User registered successfully!'})

@main.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    if user and check_password_hash(user.password, data['password']):
        token = encode_auth_token(user.id)
        print(f"Login token: {token}")
        return jsonify({'message': 'Login successful!', 'token': token})
    return jsonify({'message': 'Invalid credentials!'}), 401

@main.route('/services', methods=['POST'])
@token_required
def create_service(user_id):
    data = request.get_json()
    new_service = Service(
        title=data['title'],
        description=data['description'],
        price=data['price'],
        user_id=user_id
    )
    db.session.add(new_service)
    db.session.commit()
    return jsonify({'message': 'Service created successfully!'})

@main.route('/services', methods=['GET'])
def get_services():
    services = Service.query.all()
    services_list = [{'id': s.id, 'title': s.title, 'description': s.description, 'price': s.price, 'user_id': s.user_id} for s in services]
    return jsonify(services_list)

@main.route('/services/<int:id>', methods=['PUT'])
@token_required
def update_service(user_id, id):
    data = request.get_json()
    service = Service.query.get(id)
    if not service:
        return jsonify({'message': 'Service not found!'}), 404

    if service.user_id != user_id:
        return jsonify({'message': 'Unauthorized action!'}), 403

    service.title = data.get('title', service.title)
    service.description = data.get('description', service.description)
    service.price = data.get('price', service.price)
    db.session.commit()
    return jsonify({'message': 'Service updated successfully!'})

@main.route('/services/<int:id>', methods=['DELETE'])
@token_required
def delete_service(user_id, id):
    try:
        print(f"DEBUG - Delete service: user_id={user_id}, service_id={id}")
        service = Service.query.get(id)
        
        if not service:
            return jsonify({'message': 'Service not found!'}), 404

        if service.user_id != user_id:
            return jsonify({'message': 'Unauthorized action!'}), 403

        service.is_deleted = True
        service.deleted_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'message': 'Service deleted successfully!'})
    except Exception as e:
        db.session.rollback()
        print(f"ERROR - Delete service failed: {str(e)}")
        return jsonify({'message': 'Failed to delete service'}), 500

@main.route('/transactions', methods=['POST'])
@token_required
def create_transaction(user_id):
    try:
        data = request.get_json()
        is_valid, error = Transaction.validate_transaction(data['service_id'], user_id)
        
        if not is_valid:
            return jsonify({'message': error}), 400

        service = Service.query.get(data['service_id'])
        transaction = Transaction(
            service_id=service.id,
            buyer_id=user_id,
            seller_id=service.user_id,
            amount=service.price
        )
        
        db.session.add(transaction)
        db.session.commit()
        
        return jsonify({
            'message': 'Transaction created successfully',
            'transaction': transaction.to_dict()
        })

    except Exception as e:
        db.session.rollback()
        print(f"Error creating transaction: {str(e)}")
        return jsonify({'message': 'Transaction failed'}), 500

@main.route('/transactions', methods=['GET'])
@token_required
def get_transactions(user_id):
    try:
        transactions = Transaction.query.filter(
            (Transaction.buyer_id == user_id) | 
            (Transaction.seller_id == user_id)
        ).all()
        
        return jsonify([t.to_dict() for t in transactions])
    except Exception as e:
        print(f"Error fetching transactions: {str(e)}")
        return jsonify({'message': 'Failed to fetch transactions'}), 500

from flask import Flask
from .auth import auth_bp
from .health import health_bp
from .admin import admin_bp
from .providers import providers_bp
from .profiles import profiles_bp
from .bookings import bookings_bp
from .payments import payments_bp
from .search import search_bp

def register_blueprints(app: Flask):
    """Register all blueprints for the application"""
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(health_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(providers_bp, url_prefix='/api/providers')
    app.register_blueprint(services_bp, url_prefix='/api/services')
    app.register_blueprint(profiles_bp, url_prefix='/api/profiles')
    app.register_blueprint(bookings_bp, url_prefix='/api/bookings')
    app.register_blueprint(payments_bp, url_prefix='/api/payments')
    app.register_blueprint(search_bp, url_prefix='/api/search')

__all__ = ['register_blueprints']