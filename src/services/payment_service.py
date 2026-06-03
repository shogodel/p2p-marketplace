import stripe
from models import db, Payment, PaymentStatus
from datetime import datetime, timezone

class PaymentService:
    def __init__(self, api_key):
        self.api_key = api_key
        stripe.api_key = api_key

    def create_payment_intent(self, booking_id, amount, currency='USD'):
        """Create a payment intent with Stripe"""
        # Validate amount first
        if amount <= 0:
            raise ValueError("Amount must be positive")

        # Convert amount to cents for Stripe
        amount_cents = int(amount * 100)
        
        try:
            # Create Stripe payment intent
            intent = stripe.PaymentIntent.create(
                amount=amount_cents,
                currency=currency,
                metadata={'booking_id': booking_id}
            )
        except stripe.error.StripeError as e:
            raise ValueError(f"Stripe error: {str(e)}")

        # Create payment record
        payment = Payment(
            booking_id=booking_id,
            amount=amount,
            currency=currency,
            status=PaymentStatus.PENDING,
            stripe_payment_intent_id=intent.id
        )
        
        db.session.add(payment)
        db.session.commit()

        return intent.client_secret

    def handle_webhook_event(self, payload, signature):
        """Handle Stripe webhook events"""
        try:
            event = stripe.Webhook.construct_event(
                payload, signature, self.api_key
            )
        except ValueError as e:
            raise ValueError('Invalid payload')
        except stripe.error.SignatureVerificationError as e:
            raise ValueError('Invalid signature')

        if event.type == 'payment_intent.succeeded':
            payment_intent = event.data.object
            payment = Payment.query.filter_by(
                stripe_payment_intent_id=payment_intent.id
            ).first()
            
            if payment:
                payment.status = PaymentStatus.COMPLETED
                payment.completed_at = datetime.now(timezone.utc)
                db.session.commit()

        return True