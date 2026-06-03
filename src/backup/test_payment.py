import pytest
from datetime import datetime
from models import db, Payment, PaymentStatus, PaymentMethod, Booking, User, Service

def test_create_payment(app):
    with app.app_context():
        # Create test booking first
        booking = Booking.query.first()
        
        payment = Payment(
            booking_id=booking.id,
            amount=100.0,
            payment_method=PaymentMethod.CREDIT_CARD,
            transaction_id='test_transaction'
        )
        
        db.session.add(payment)
        db.session.commit()
        
        assert payment.id is not None
        assert payment.status == PaymentStatus.PENDING
        assert payment.amount == 100.0