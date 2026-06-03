from enum import Enum
from datetime import datetime
from . import db
from .base_model import BaseModel

class PaymentStatus(Enum):
    PENDING = 'pending'
    COMPLETED = 'completed'
    FAILED = 'failed'
    REFUNDED = 'refunded'

class PaymentMethod(Enum):
    CREDIT_CARD = 'credit_card'
    PAYPAL = 'paypal'
    STRIPE = 'stripe'

class Payment(BaseModel):
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    currency = db.Column(db.String(3), default='USD')
    status = db.Column(db.Enum(PaymentStatus), default=PaymentStatus.PENDING)
    stripe_payment_intent_id = db.Column(db.String(255), unique=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    booking = db.relationship('Booking', backref=db.backref('payment', uselist=False))
    
    def to_dict(self):
        return {
            'id': self.id,
            'booking_id': self.booking_id,
            'amount': self.amount,
            'currency': self.currency,
            'status': self.status.value,
            'payment_method': self.payment_method.value if self.payment_method else None,
            'transaction_id': self.transaction_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }