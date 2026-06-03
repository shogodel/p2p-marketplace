from flask import Blueprint, request, jsonify
from models import db
from models.review import Review
from models.service import Service
from routes.auth import token_required

reviews_bp = Blueprint('reviews', __name__)

@reviews_bp.route('/services/<int:service_id>/reviews', methods=['POST'])
@token_required
def create_review(current_user, service_id):
    data = request.get_json()
    
    review = Review(
        rating=data['rating'],
        comment=data.get('comment', ''),
        service_id=service_id,
        user_id=current_user.id
    )
    
    db.session.add(review)
    
    # Update service average rating
    service = Service.query.get_or_404(service_id)
    reviews = Review.query.filter_by(service_id=service_id).all()
    service.average_rating = sum(r.rating for r in reviews) / len(reviews)
    
    db.session.commit()
    return jsonify({'message': 'Review added successfully'})