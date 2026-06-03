from models import db, BaseModel
from enum import Enum
from datetime import datetime
from sqlalchemy.orm import validates
from sqlalchemy import event
from .user_profile import UserProfile  # Import UserProfile model

class ReviewStatus(Enum):
    PENDING = 'pending'
    APPROVED = 'approved'
    REJECTED = 'rejected'

class Review(BaseModel):
    __tablename__ = 'reviews'
    
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)
    provider_profile_id = db.Column(db.Integer, db.ForeignKey('user_profiles.id'), nullable=False)
    reviewer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = db.Column(db.Enum(ReviewStatus), default=ReviewStatus.PENDING)
    reported = db.Column(db.Boolean, default=False)
    report_reason = db.Column(db.Text)

    # Relationships
    booking = db.relationship('Booking', backref='review')
    reviewer = db.relationship('models.user.User', backref='reviews_given')
    provider_profile = db.relationship('models.user_profile.UserProfile', backref='reviews_received')
    service = db.relationship('Service', backref='reviews')
    user_profile = db.relationship('models.user_profile.UserProfile', 
                                 back_populates='reviews',
                                 foreign_keys=[provider_profile_id])

    @validates('rating')
    def validate_rating(self, key, value):
        if not isinstance(value, int) or not 1 <= value <= 5:
            raise ValueError('Rating must be an integer between 1 and 5')
        return value

    @validates('status')
    def validate_status(self, key, value):
        valid_statuses = [ReviewStatus.PENDING, ReviewStatus.APPROVED, ReviewStatus.REJECTED]
        if value not in valid_statuses:
            raise ValueError(f'Status must be one of: {", ".join([status.value for status in valid_statuses])}')
        return value

    def to_dict(self):
        return {
            'id': self.id,
            'provider_id': self.provider_profile_id,
            'reviewer_id': self.reviewer_id,
            'service_id': self.service_id,
            'rating': self.rating,
            'comment': self.comment,
            'status': self.status.value,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

@event.listens_for(Review, 'after_insert')
def update_provider_rating(mapper, connection, target):
    if target.status == ReviewStatus.APPROVED:
        provider = db.session.get(UserProfile, target.provider_profile_id)
        reviews = Review.query.filter_by(
            provider_id=target.provider_profile_id,
            status=ReviewStatus.APPROVED
        ).all()
        provider.rating = sum(r.rating for r in reviews) / len(reviews)
        provider.total_reviews = len(reviews)
        db.session.commit()