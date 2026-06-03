from enum import Enum
from . import db
from .base_model import BaseModel

class BookingStatus(Enum):
    PENDING = 'pending'
    CONFIRMED = 'confirmed'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'

class Booking(BaseModel):
    __tablename__ = 'bookings'
    
    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    status = db.Column(db.Enum(BookingStatus), default=BookingStatus.PENDING)
    scheduled_time = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer)  # in minutes
    notes = db.Column(db.Text)
    
    # Relationships
    service = db.relationship('Service', backref='bookings')
    user = db.relationship('User', backref='bookings')