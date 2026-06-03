from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData

app = Flask(__name__)

# Define naming convention for constraints
convention = {
    "ix": 'ix_%(column_0_label)s',
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}

metadata = MetaData(naming_convention=convention)
db = SQLAlchemy(metadata=metadata)

from .base_model import BaseModel
from .profile import ProviderProfile, SeekerProfile
from .user import User, UserRole
from .service import Service, ServiceType
from .booking import Booking, BookingStatus
from .payment import Payment, PaymentStatus

__all__ = [
    'db', 'BaseModel',
    'User', 'UserRole',
    'Service', 'ServiceType',
    'Booking', 'BookingStatus',
    'Payment', 'PaymentStatus'
]

@app.route('/api/health')
def health_check():
    try:
        # Database check
        db.session.execute('SELECT 1')
        db_status = 'healthy'
    except Exception as e:
        db_status = f'unhealthy: {str(e)}'
    
    return jsonify({
        'status': 'healthy',
        'database': db_status,
        'version': '1.0.0'
    })