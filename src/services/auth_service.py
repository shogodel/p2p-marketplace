from models import db, User, UserRole

class AuthService:
    @staticmethod
    def create_user(email, password, role=UserRole.SEEKER):
        user = User(email=email, role=role)
        user.set_password(password)
        return user