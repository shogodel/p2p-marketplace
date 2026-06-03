from flask import Blueprint, request, jsonify
from services.search_service import SearchService


search_bp = Blueprint('search', __name__)

@search_bp.route('/providers', methods=['GET'])
def search_providers():
    filters = {
        'location': request.args.get('location'),
        'service_type': request.args.get('service_type'),
        'price_range': [
            float(request.args.get('min_price', 0)),
            float(request.args.get('max_price', 1000))
        ],
        'languages': request.args.getlist('languages'),
        'rating': float(request.args.get('rating', 0))
    }
    
    results = SearchService.search_providers(filters)
    return jsonify([provider.to_dict() for provider in results])

@search_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = Service.query.with_entities(Service.category).distinct().all()
    return jsonify([cat[0] for cat in categories])