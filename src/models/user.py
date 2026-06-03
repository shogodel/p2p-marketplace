from enum import Enum
from datetime import datetime, timedelta
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import secrets
from .base_model import BaseModel
from .profile import ProviderProfile, SeekerProfile

db = SQLAlchemy()

class UserRole(Enum):
    ADMIN = 'ADMIN'
    PROVIDER = 'PROVIDER'
    SEEKER = 'SEEKER'

class User(BaseModel):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    role = db.Column(db.Enum(UserRole), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    email_verified = db.Column(db.Boolean, default=False)
    verification_token = db.Column(db.String(100))
    token_expiration = db.Column(db.DateTime)

    # Add relationships
    provider_profile = db.relationship('ProviderProfile', uselist=False, backref='user')
    seeker_profile = db.relationship('SeekerProfile', uselist=False, backref='user')

    @property
    def password(self):
        """Prevent password access"""
        raise AttributeError('password is not a readable attribute')

    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)

    def generate_verification_token(self):
        """Generate email verification token"""
        self.verification_token = secrets.token_urlsafe(32)
        self.token_expiration = datetime.utcnow() + timedelta(hours=24)
        return self.verification_token

    def verify_email(self, token):
        """Verify email with token"""
        if (not self.verification_token or 
            self.verification_token != token or 
            self.token_expiration < datetime.utcnow()):
            return False
        self.email_verified = True
        self.verification_token = None
        self.token_expiration = None
        return True

    def create_profile(self):
        """Create appropriate profile based on user role"""
        if self.role == UserRole.PROVIDER and not self.provider_profile:
            profile = ProviderProfile(user_id=self.id)
            db.session.add(profile)
        elif self.role == UserRole.SEEKER and not self.seeker_profile:
            profile = SeekerProfile(user_id=self.id)
            db.session.add(profile)

    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'role': self.role.value,
            'email_verified': self.email_verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class UserProfile(db.Model):
    __tablename__ = 'user_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Basic Info
    display_name = db.Column(db.String(100))
    bio = db.Column(db.Text)
    avatar_url = db.Column(db.String(255))
    
    # Specialization
    practitioner_type = db.Column(db.String(50))  # psychic, astrologer, tarot, etc.
    expertise_level = db.Column(db.String(20))    # novice, adept, master, elder
    
    # Verification
    verification_status = db.Column(db.String(20), default='unverified')
    verified_at = db.Column(db.DateTime)
    verification_details = db.Column(db.JSON)
    
    # Spiritual Background
    years_of_practice = db.Column(db.Integer)
    traditions = db.Column(db.JSON)  # Array of spiritual traditions
    certifications = db.Column(db.JSON)  # Array of certification objects
    
    # Stats
    rating = db.Column(db.Float, default=0.0)
    total_readings = db.Column(db.Integer, default=0)
    total_reviews = db.Column(db.Integer, default=0)
    success_rate = db.Column(db.Float, default=0.0)
    
    # Schedule
    availability = db.Column(db.JSON)  # Weekly schedule
    timezone = db.Column(db.String(50))
    
    # Preferences
    reading_styles = db.Column(db.JSON)  # Array of preferred reading styles
    languages = db.Column(db.JSON)  # Array of languages spoken
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        db.Index('idx_user_profile_type', 'practitioner_type'),
        db.Index('idx_user_verification', 'verification_status'),
        db.Index('idx_user_rating', 'rating'),
    )