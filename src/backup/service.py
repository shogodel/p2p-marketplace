from models import db, BaseModel
from datetime import datetime
from sqlalchemy.orm import validates
from enum import Enum

class ServiceCategory(Enum):
    PSYCHIC = 'psychic'
    ASTROLOGY = 'astrology'
    NUMEROLOGY = 'numerology'
    CARD = 'card'
    DREAM = 'dream'
    PALMISTRY = 'palmistry'
    WITCHCRAFT = 'witchcraft'
    HEALING = 'healing'

class PricingModel(Enum):
    PER_SESSION = 'per_session'
    PER_MINUTE = 'per_minute'
    SUBSCRIPTION = 'subscription'

class Service(BaseModel):
    __tablename__ = 'services'
    
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('user_profiles.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.Enum(ServiceCategory), nullable=False)
    pricing_model = db.Column(db.Enum(PricingModel), default=PricingModel.PER_SESSION)
    price = db.Column(db.Float, nullable=False)
    duration = db.Column(db.Integer)  # in minutes
    is_featured = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Unique backref names
    service_bookings = db.relationship('Booking', backref='service_ref', lazy='dynamic')
    service_reviews = db.relationship('Review', backref='service_ref', lazy='dynamic')
    provider = db.relationship('UserProfile', backref='provider_services')
    bookings = db.relationship('Booking', backref='service_booking', lazy='dynamic')
    reviews = db.relationship('Review', backref='service_review', lazy='dynamic')

    @validates('price')
    def validate_price(self, key, value):
        if value <= 0:
            raise ValueError('Price must be greater than 0')
        return value

    def to_dict(self):
        return {
            'id': self.id,
            'provider_id': self.provider_id,
            'name': self.title,
            'description': self.description,
            'category': self.category.value,
            'pricing_model': self.pricing_model.value,
            'price': self.price,
            'duration': self.duration,
            'is_featured': self.is_featured,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }