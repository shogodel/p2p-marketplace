from . import db
from datetime import datetime
from sqlalchemy.orm import validates

class UserProfile(db.Model):
    __tablename__ = 'user_profiles'
    __table_args__ = (
        db.Index('idx_user_profile_type_unique', 'practitioner_type', unique=False),
        db.Index('idx_user_profile_rating', 'rating', unique=False),
        {'extend_existing': True}
    )
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    # Basic Info
    display_name = db.Column(db.String(100))
    bio = db.Column(db.Text)
    avatar_url = db.Column(db.String(255))
    
    # Professional Info
    practitioner_type = db.Column(db.String(50))
    expertise_level = db.Column(db.String(50))
    years_of_practice = db.Column(db.Integer)
    traditions = db.Column(db.JSON)
    certifications = db.Column(db.JSON)
    abilities = db.Column(db.JSON)
    reading_style = db.Column(db.String(100))
    
    # Stats
    rating = db.Column(db.Float, default=0.0)
    total_reviews = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = db.relationship('models.user.User', back_populates='profile')
    reviews = db.relationship('models.review.Review', 
                            back_populates='user_profile',
                            lazy='dynamic',
                            cascade='all, delete-orphan')

    @validates('practitioner_type', 'expertise_level')
    def validate_fields(self, key, value):
        if not value:
            raise ValueError(f'{key} cannot be empty')
        return value

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'display_name': self.display_name,
            'bio': self.bio,
            'avatar_url': self.avatar_url,
            'practitioner_type': self.practitioner_type,
            'expertise_level': self.expertise_level,
            'profile_picture': self.profile_picture,
            'profile_video': self.profile_video,
            'traditions': self.traditions,
            'abilities': self.abilities,
            'reading_style': self.reading_style,
            'rating': self.rating,
            'total_reviews': self.total_reviews,
            'is_verified': self.is_verified,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }