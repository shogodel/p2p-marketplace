import pytest
from app import create_app
from models import db as _db, User, UserRole, Service, ServiceType
from config import Config

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres@localhost/marketplace_test'
    WTF_CSRF_ENABLED = False

@pytest.fixture(scope='session')
def app():
    """Create application for the tests."""
    _app = create_app(TestConfig)  # Use TestConfig class instead of string
    return _app

@pytest.fixture(scope='function')
def db(app):
    """Create fresh database for each test"""
    with app.app_context():
        _db.drop_all()
        _db.create_all()
        yield _db
        _db.session.remove()
        _db.drop_all()

@pytest.fixture
def client(app, db):
    """Create test client with clean database"""
    return app.test_client()

@pytest.fixture
def user_data():
    return {
        'email': 'test@example.com',
        'password': 'test1234',
        'role': 'seeker'
    }

@pytest.fixture
def test_user(db):
    """Create test user"""
    user = User(
        email='test@example.com',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()
    return user

@pytest.fixture
def test_service(db, test_user):
    """Create test service"""
    service = Service(
        name='Test Service',
        description='Test Description',
        price=100.00,
        type=ServiceType.CLEANING,
        provider_id=test_user.id
    )
    db.session.add(service)
    db.session.commit()
    return service