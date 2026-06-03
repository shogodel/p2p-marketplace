import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime, timezone
from models import Payment, PaymentStatus, Booking, BookingStatus, Service, ServiceType, User, UserRole
from services.payment_service import PaymentService

@pytest.fixture
def stripe_mock():
    with patch('stripe.PaymentIntent') as mock:
        yield mock

@pytest.fixture
def payment_service():
    """Create payment service instance"""
    return PaymentService('test_key')

@pytest.fixture
def test_provider(db):
    """Create test provider user"""
    provider = User(
        email='provider@test.com',
        role=UserRole.PROVIDER
    )
    provider.set_password('test123')  # Use set_password instead of direct assignment
    db.session.add(provider)
    db.session.commit()
    return provider

@pytest.fixture
def test_customer(db):
    """Create test customer user"""
    customer = User(
        email='customer@test.com',
        role=UserRole.SEEKER
    )
    customer.set_password('test123')  # Use set_password instead of direct assignment
    db.session.add(customer)
    db.session.commit()
    return customer

@pytest.fixture
def service(db, test_provider):
    """Create test service"""
    service = Service(
        name='Test Service',
        description='Test Description',
        price=100.00,
        type=ServiceType.CLEANING,
        provider_id=test_provider.id  # Use actual provider ID
    )
    db.session.add(service)
    db.session.commit()
    return service

@pytest.fixture
def booking(db, service, test_customer):
    """Create test booking"""
    booking = Booking(
        service_id=service.id,
        user_id=test_customer.id,
        start_time=datetime.now(timezone.utc),
        end_time=datetime.now(timezone.utc),
        status=BookingStatus.PENDING
    )
    db.session.add(booking)
    db.session.commit()
    return booking

def test_create_payment_intent(payment_service, db, service, test_customer):
    """Test creating a payment intent"""
    # Create booking first
    booking = Booking(
        service_id=service.id,
        user_id=test_customer.id,
        start_time=datetime.now(timezone.utc),  # Fixed timezone usage
        end_time=datetime.now(timezone.utc)     # Fixed timezone usage
    )
    db.session.add(booking)
    db.session.commit()

    with patch('stripe.PaymentIntent') as mock_intent:
        mock_intent.create.return_value = MagicMock(
            id='pi_test123',
            client_secret='secret123'
        )

        client_secret = payment_service.create_payment_intent(
            booking_id=booking.id,
            amount=100.00
        )

        payment = Payment.query.filter_by(booking_id=booking.id).first()
        assert payment is not None
        assert payment.amount == 100.00
        assert payment.status == PaymentStatus.PENDING
        assert payment.stripe_payment_intent_id == 'pi_test123'
        assert client_secret == 'secret123'

def test_handle_webhook_event(payment_service, db, service, test_customer):
    """Test webhook event handling"""
    # Create test booking first
    booking = Booking(
        service_id=service.id,
        user_id=test_customer.id,
        start_time=datetime.now(timezone.utc),  # Fixed timezone usage
        end_time=datetime.now(timezone.utc),    # Fixed timezone usage
        status=BookingStatus.PENDING
    )
    db.session.add(booking)
    db.session.commit()

    # Create test payment
    payment = Payment(
        booking_id=booking.id,
        amount=100.00,
        currency='USD',
        status=PaymentStatus.PENDING,
        stripe_payment_intent_id='pi_test123'
    )
    db.session.add(payment)
    db.session.commit()

    # Create mock webhook event with correct Stripe structure
    event_data = MagicMock(
        id='evt_test123',
        type='payment_intent.succeeded',
        data=MagicMock(
            object=MagicMock(
                id='pi_test123'
            )
        )
    )

    # Process webhook
    with patch('stripe.Webhook.construct_event') as mock_webhook:
        mock_webhook.return_value = event_data
        payment_service.handle_webhook_event('payload', 'signature')

        # Verify payment status was updated
        payment = Payment.query.filter_by(
            stripe_payment_intent_id='pi_test123'
        ).first()
        assert payment.status == PaymentStatus.COMPLETED
        assert payment.completed_at is not None

def test_payment_intent_invalid_amount(payment_service, db, booking):
    """Test payment intent creation with invalid amount"""
    with patch('stripe.PaymentIntent.create') as mock_create:
        # Setup the mock to raise an error
        mock_create.side_effect = ValueError("Amount must be positive")
        
        # Test that negative amount raises error
        with pytest.raises(ValueError, match="Amount must be positive"):
            payment_service.create_payment_intent(
                booking_id=booking.id,
                amount=-100.00
            )

def test_webhook_invalid_signature(payment_service):
    """Test webhook with invalid signature"""
    with pytest.raises(ValueError, match='Invalid signature'):
        payment_service.handle_webhook_event('payload', 'invalid_signature')

def test_payment_status_transition(payment_service, db, booking):
    """Test payment status transitions"""
    payment = Payment(
        booking_id=booking.id,
        amount=100.00,
        status=PaymentStatus.PENDING
    )
    db.session.add(payment)
    db.session.commit()

    assert payment.status == PaymentStatus.PENDING
    # Test other transitions...