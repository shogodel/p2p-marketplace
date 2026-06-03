from . import db
from .base_model import BaseModel
from enum import Enum

class ServiceType(Enum):
    CLEANING = 'cleaning'
    REPAIR = 'repair'
    MAINTENANCE = 'maintenance'

class Service(BaseModel):
    __tablename__ = 'services'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    type = db.Column(db.Enum(ServiceType), nullable=False)
    provider_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Relationships
    provider = db.relationship('User', backref='services')
    bookings = db.relationship('Booking', backref='service', lazy=True)