from flask import Blueprint, request, jsonify, current_app
from functools import wraps
import jwt
from models import db
from models.service import Service
from models.user import User
from models.review import Review
from datetime import datetime
from sqlalchemy import or_

services_bp = Blueprint('services', __name__)

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        try:
            data = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = User.query.get(data['user_id'])
        except:
            return jsonify({'error': 'Token is invalid'}), 401
        return f(current_user, *args, **kwargs)
    return decorated

def provider_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        try:
            data = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = User.query.get(data['user_id'])
            if not current_user.is_provider:
                return jsonify({'error': 'User is not a provider'}), 403
        except:
            return jsonify({'error': 'Token is invalid'}), 401
        return f(current_user, *args, **kwargs)
    return decorated

@services_bp.route('/', methods=['POST'])
@provider_required
def create_service():
    data = request.get_json()
    service = Service(
        provider_id=request.user.profile.id,
        name=data['name'],
        description=data['description'],
        category=data['category'],
        pricing_model=data.get('pricing_model', 'per_session'),
        price=data['price'],
        duration=data.get('duration')
    )
    db.session.add(service)
    db.session.commit()
    return jsonify(service.to_dict()), 201

@services_bp.route('/', methods=['GET'])
@token_required
def get_services(current_user):
    services = Service.query.all()
    return jsonify([{
        'id': s.id,
        'title': s.title,
        'description': s.description,
        'price': s.price,
        'category': s.category,
        'subcategory': s.subcategory,
        'user_id': s.user_id,
        'created_at': s.created_at.isoformat()
    } for s in services])

@services_bp.route('/<int:service_id>', methods=['GET'])
@token_required
def get_service(current_user, service_id):
    service = Service.query.get_or_404(service_id)
    return jsonify({
        'id': service.id,
        'title': service.title,
        'description': service.description,
        'price': service.price,
        'category': service.category,
        'subcategory': service.subcategory,
        'user_id': service.user_id,
        'created_at': service.created_at.isoformat()
    })

@services_bp.route('/<int:service_id>', methods=['PUT'])
@provider_required
def update_service(service_id):
    service = Service.query.get_or_404(service_id)
    if service.provider_id != request.user.profile.id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    for key, value in data.items():
        setattr(service, key, value)
    
    db.session.commit()
    return jsonify(service.to_dict())

@services_bp.route('/<int:service_id>', methods=['DELETE'])
@token_required
def delete_service(current_user, service_id):
    service = Service.query.get_or_404(service_id)
    if service.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403
        
    db.session.delete(service)
    db.session.commit()
    return jsonify({'message': 'Service deleted successfully'})

@services_bp.route('/<int:service_id>/reviews', methods=['POST'])
@token_required
def add_review(current_user, service_id):
    data = request.get_json()
    service = Service.query.get_or_404(service_id)
    
    review = Review(
        rating=data['rating'],
        comment=data.get('comment', ''),
        service_id=service_id,
        user_id=current_user.id
    )
    
    db.session.add(review)
    db.session.commit()
    
    return jsonify({'message': 'Review added successfully'})

@services_bp.route('/<int:service_id>/reviews', methods=['POST'])
@token_required
def create_review(current_user, service_id):
    data = request.get_json()
    
    if not all(k in data for k in ['rating', 'comment']):
        return jsonify({'error': 'Missing required fields'}), 400
        
    review = Review(
        rating=data['rating'],
        comment=data['comment'],
        service_id=service_id,
        user_id=current_user.id
    )
    
    db.session.add(review)
    db.session.commit()
    
    return jsonify({'message': 'Review added successfully'})

@services_bp.route('/search', methods=['GET'])
def search_services():
    # Get search parameters
    query = request.args.get('q', '')
    category = request.args.get('category')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)

    # Build query
    services_query = Service.query

    if query:
        services_query = services_query.filter(
            or_(
                Service.title.ilike(f'%{query}%'),
                Service.description.ilike(f'%{query}%')
            )
        )

    if category:
        services_query = services_query.filter(Service.category == category)
    
    if min_price is not None:
        services_query = services_query.filter(Service.price >= min_price)
    
    if max_price is not None:
        services_query = services_query.filter(Service.price <= max_price)

    # Pagination
    paginated = services_query.paginate(page=page, per_page=per_page)

    return jsonify({
        'items': [service.to_dict() for service in paginated.items],
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page
    })