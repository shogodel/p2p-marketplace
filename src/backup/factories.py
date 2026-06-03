from models import User, UserRole
from datetime import datetime, timedelta
import random

def create_user(email='test@example.com', role=UserRole.SEEKER, password='test123'):
    user = User(email=email, role=role)
    user.set_password(password)
    return user

def create_provider_profile(provider, **kwargs):
    defaults = {
        'display_name': 'Test Provider',
        'practitioner_type': 'psychic',
        'expertise_level': 'expert',
        'traditions': ['tarot', 'astrology'],
        'rating': 4.5
    }
    defaults.update(kwargs)
    return UserProfile(user=provider, **defaults)

def create_test_user(email='test@example.com', password='test123', role=UserRole.SEEKER):
    """Create a test user with basic attributes"""
    user = User(email=email, role=role)
    user.set_password(password)
    return user

class UserFactory:
    @staticmethod
    def create_user(**kwargs):
        """Create a user with default values that can be overridden"""
        default_args = {
            'email': f'user_{datetime.now().timestamp()}@example.com',
            'password': 'test123',
            'role': UserRole.SEEKER
        }
        default_args.update(kwargs)
        
        user = User(
            email=default_args['email'],
            role=default_args['role']
        )
        user.set_password(default_args['password'])
        return user

class UserProfileFactory:
    @staticmethod
    def create_profile(user, **kwargs):
        default_args = {
            'display_name': f'Profile_{datetime.now().timestamp()}',
            'bio': 'Test bio description',
            'user_id': user.id,
            'practitioner_type': 'tarot_reader',
            'expertise_level': 'intermediate',
            'traditions': ['celtic', 'rider_waite'],
            'abilities': ['clairvoyance', 'mediumship'],
            'reading_style': 'compassionate and direct',
            'rating': 4.5,
            'total_reviews': 10
        }
        default_args.update(kwargs)
        return UserProfile(**default_args)

class ServiceFactory:
    @staticmethod
    def create_service(provider, **kwargs):
        default_args = {
            'title': f'Service {datetime.now().timestamp()}',
            'price': 100.0,
            'duration': 60,
            'provider_id': provider.id
        }
        default_args.update(kwargs)
        return Service(**default_args)

class BookingFactory:
    @staticmethod
    def create_booking(service, client, **kwargs):
        default_args = {
            'service_id': service.id,
            'client_id': client.id,
            'provider_id': service.provider_id,
            'start_time': datetime.now() + timedelta(days=1),
            'end_time': datetime.now() + timedelta(days=1, hours=1),
            'status': 'pending',
            'amount': service.price
        }
        default_args.update(kwargs)
        return Booking(**default_args)

class ReviewFactory:
    @staticmethod
    def create_review(booking, **kwargs):
        default_args = {
            'booking_id': booking.id,
            'reviewer_id': booking.client_id,
            'provider_id': booking.provider_id,
            'rating': random.randint(4, 5),
            'comment': 'Great service!',
            'created_at': datetime.now()
        }
        default_args.update(kwargs)
        return Review(**default_args)