from datetime import datetime
from models.user import db
from models.service import Service

class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)
    buyer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    seller_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    service = db.relationship('Service', backref='transactions')
    buyer = db.relationship('User', foreign_keys=[buyer_id], backref='purchases')
    seller = db.relationship('User', foreign_keys=[seller_id], backref='sales')

    def __init__(self, service_id, buyer_id, seller_id, amount):
        self.service_id = service_id
        self.buyer_id = buyer_id
        self.seller_id = seller_id
        self.amount = amount
        self.status = 'pending'

    @staticmethod
    def validate_transaction(service_id, buyer_id):
        service = Service.query.get(service_id)
        if not service:
            return False, "Service not found"
        if service.user_id == buyer_id:
            return False, "Cannot buy own service"
        return True, None

    def to_dict(self):
        return {
            'id': self.id,
            'service_id': self.service_id,
            'buyer_id': self.buyer_id,
            'seller_id': self.seller_id,
            'amount': self.amount,
            'status': self.status,
            'timestamp': self.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        }