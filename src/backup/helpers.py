from tests.factories import UserFactory, UserProfileFactory, ServiceFactory, BookingFactory, ReviewFactory
from models import db, UserRole, User

class TestDataHelper:
    @staticmethod
    def create_provider_with_service():
        provider = UserFactory.create_user(role='provider')
        db.session.add(provider)
        db.session.flush()
        
        profile = UserProfileFactory.create_profile(provider)
        db.session.add(profile)
        db.session.flush()
        
        service = ServiceFactory.create_service(provider)
        db.session.add(service)
        db.session.commit()
        
        return provider, profile, service

    @staticmethod
    def create_booking_with_review():
        provider, profile, service = TestDataHelper.create_provider_with_service()
        
        # Create client
        client = UserFactory.create_user(role=UserRole.SEEKER)
        db.session.add(client)
        db.session.flush()

        # Create booking
        booking = BookingFactory.create_booking(service, client)
        db.session.add(booking)
        db.session.flush()

        # Create review
        review = ReviewFactory.create_review(booking)
        db.session.add(review)
        db.session.commit()

        return {
            'provider': provider,
            'profile': profile,
            'service': service,
            'client': client,
            'booking': booking,
            'review': review
        }

def create_test_user(email='test@example.com', password='test123', role=UserRole.SEEKER):
    """Helper function to create a test user"""
    user = User(email=email, role=role)
    user.set_password(password)
    return user