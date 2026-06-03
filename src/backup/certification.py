from . import db
from datetime import datetime

class Certification(db.Model):
    __tablename__ = 'certifications'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    title = db.Column(db.String(100), nullable=False)
    issuing_organization = db.Column(db.String(100))
    issue_date = db.Column(db.DateTime)
    expiry_date = db.Column(db.DateTime)
    certification_url = db.Column(db.String(255))
    verification_status = db.Column(db.String(20), default='pending')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)