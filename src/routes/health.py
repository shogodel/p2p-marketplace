from flask import Flask, Blueprint, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from models import db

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

# Import models in dependency order
from models import User, UserRole
__all__ = [
    'db',
    'User',
    'UserRole',
    'UserProfile',
    'Service',
    'ServiceCategory',
    'PricingModel',
    'Booking',
    'Payment',
    'PaymentStatus',
    'PaymentMethod',
    'Review',
    'SearchHistory'
]

health_bp = Blueprint('health', __name__)

@health_bp.route('/health')
def health_check():
    """Health check endpoint to verify service and database status"""
    try:
        db.session.execute('SELECT 1')
        db_status = 'healthy'
    except Exception as e:
        db_status = f'unhealthy: {str(e)}'
    
    return jsonify({
        'status': 'healthy',
        'database': db_status,
        'version': '1.0.0'
    })

app.register_blueprint(health_bp, url_prefix='/api')