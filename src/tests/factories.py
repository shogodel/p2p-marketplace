from models import User, UserRole

def create_test_user(email='test@example.com', password='test123', role=UserRole.SEEKER):
    """Create a test user with basic attributes"""
    user = User(email=email, role=role)
    user.set_password(password)
    return user