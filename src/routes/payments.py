from flask import Blueprint, request, jsonify
from services.payment_service import PaymentService
from utils.auth import jwt_required
import stripe
from datetime import datetime
from models import db  

payments_bp = Blueprint('payments', __name__)
payment_service = PaymentService(stripe.api_key)

@payments_bp.route('/create-payment-intent', methods=['POST'])
@jwt_required
def create_payment_intent():
    try:
        data = request.json
        client_secret = payment_service.create_payment_intent(
            booking_id=data['booking_id'],
            amount=data['amount'],
            currency=data.get('currency', 'USD')
        )
        return jsonify({'client_secret': client_secret})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@payments_bp.route('/webhook', methods=['POST'])
def webhook():
    payload = request.data
    signature = request.headers.get('Stripe-Signature')
    
    try:
        payment_service.handle_webhook_event(payload, signature)
        return jsonify({'status': 'success'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@payments_bp.route('/process', methods=['POST'])
@jwt_required
def process_payment():
    try:
        data = request.get_json()
        payment = Payment(
            booking_id=data['booking_id'],
            amount=data['amount'],
            currency=data.get('currency', 'USD'),
            payment_method=data['payment_method']
        )
        db.session.add(payment)
        db.session.commit()
        return jsonify(payment.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@payments_bp.route('/refund/<int:payment_id>', methods=['POST'])
@jwt_required
def refund_payment(payment_id):
    payment = Payment.query.get_or_404(payment_id)
    payment.status = 'refunded'
    db.session.commit()
    return jsonify({'message': 'Payment refunded'})

@payments_bp.route('/history', methods=['GET'])
@jwt_required
def payment_history():
    payments = Payment.query.filter_by(user_id=request.user_id).all()
    return jsonify([payment.to_dict() for payment in payments])