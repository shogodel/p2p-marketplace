from . import db
from .base_model import BaseModel

class ProviderProfile(BaseModel):
    __tablename__ = 'provider_profiles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True)
    business_name = db.Column(db.String(100))
    description = db.Column(db.Text)
    phone = db.Column(db.String(20))
    verified = db.Column(db.Boolean, default=False)

class SeekerProfile(BaseModel):
    __tablename__ = 'seeker_profiles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    phone = db.Column(db.String(20))