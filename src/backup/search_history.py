from . import db
from .base_model import BaseModel

class SearchHistory(BaseModel):
    __tablename__ = 'search_history'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    query = db.Column(db.String(255), nullable=False)
    filters = db.Column(db.JSON)
    results_count = db.Column(db.Integer)
    
    # Relationship
    user = db.relationship('User', backref='search_history')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'query': self.query,
            'filters': self.filters,
            'results_count': self.results_count,
            'created_at': self.created_at.isoformat()
        }