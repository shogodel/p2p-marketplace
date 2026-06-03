from flask import Blueprint, jsonify
from models import db
from models.category import Category

categories_bp = Blueprint('categories', __name__)

@categories_bp.route('/', methods=['GET'])
def get_categories():
    categories = Category.query.filter_by(parent_id=None).all()
    return jsonify([{
        'id': cat.id,
        'name': cat.name,
        'slug': cat.slug,
        'description': cat.description,
        'subcategories': [{
            'id': sub.id,
            'name': sub.name,
            'slug': sub.slug
        } for sub in cat.subcategories]
    } for cat in categories])