import pytest
from models import db, User, Service, Booking

def test_model_initialization(app):
    """Test proper model initialization order"""
    with app.app_context():
        # Clear database
        db.drop_all()
        db.create_all()
        
        # Create test data in correct order
        user = User(email='test@example.com', password='test123')
        db.session.add(user)
        db.session.commit()
        
        service = Service(
            provider_id=user.id,
            title='Test Service',
            price=100.0
        )
        db.session.add(service)
        db.session.commit()
        
        booking = Booking(
            service_id=service.id,
            client_id=user.id
        )
        db.session.add(booking)
        db.session.commit()
        
        # Verify relationships
        assert Booking.query.first().service == service
        assert Service.query.first().bookings.first() == booking