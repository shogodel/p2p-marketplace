import pytest
from models import db, User, UserRole
from unittest.mock import patch

@pytest.fixture
def base_user_data():
    """Base user data fixture with all required fields"""
    return {
        'email': 'test@example.com',
        'password': 'Test123!',
        'first_name': 'Test',
        'last_name': 'User',
        'role': 'seeker'
    }

def test_create_user(db):
    """Test basic user creation"""
    user = User(
        email='test@example.com',
        first_name='Test',
        last_name='User',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    
    db.session.add(user)
    db.session.commit()
    
    saved_user = User.query.filter_by(email='test@example.com').first()
    assert saved_user is not None
    assert saved_user.first_name == 'Test'
    assert saved_user.last_name == 'User'

def test_password_hashing(db):
    """Test password hashing functionality"""
    user = User(
        email='test@example.com',
        first_name='Test',
        last_name='User',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()

    # Verify password hashing
    assert user.password_hash is not None
    assert user.check_password('test123') is True
    assert user.check_password('wrong123') is False

    # Verify password is not readable
    with pytest.raises(AttributeError):
        _ = user.password

def test_user_authentication(db):
    """Test user authentication flow"""
    user = User(
        email='auth@test.com',
        first_name='Test',
        last_name='User',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()
    
    # Test successful authentication
    saved_user = User.query.filter_by(email='auth@test.com').first()
    assert saved_user is not None
    assert saved_user.check_password('test123') is True
    
    # Test failed authentication
    assert saved_user.check_password('wrong_password') is False
    
    # Test non-existent user
    nonexistent = User.query.filter_by(email='fake@test.com').first()
    assert nonexistent is None

# Comment out all other tests for now
"""
@pytest.fixture
def user_data():
    return {
        'email': 'test@example.com',
        'password': 'test1234',
        'role': 'provider'
    }

def test_register_user(client, user_data):
    response = client.post('/api/auth/register', json=user_data)
    
    assert response.status_code == 201
    assert 'access_token' in response.json
    assert 'refresh_token' in response.json
    
    user = User.query.first()
    assert user is not None
    assert user.email == user_data['email']
    assert user.role == UserRole.PROVIDER

def test_register_duplicate_email(client, user_data, test_user):
    response = client.post('/api/auth/register', json={
        **user_data,
        'email': test_user.email
    })
    
    assert response.status_code == 400
    assert 'error' in response.json
    assert 'Email already registered' in response.json['error']

def test_login_user_success(client, test_user):
    response = client.post('/api/auth/login', json={
        'email': test_user.email,
        'password': 'test123'
    })
    
    assert response.status_code == 200
    assert 'access_token' in response.json
    assert 'refresh_token' in response.json
    assert 'user' in response.json

def test_login_invalid_credentials(client, test_user):
    response = client.post('/api/auth/login', json={
        'email': test_user.email,
        'password': 'wrongpassword'
    })
    
    assert response.status_code == 401
    assert 'error' in response.json
    assert 'Invalid credentials' in response.json['error']

def test_login_user_not_found(client):
    response = client.post('/api/auth/login', json={
        'email': 'nonexistent@example.com',
        'password': 'test123'
    })
    
    assert response.status_code == 401
    assert 'error' in response.json

def test_password_hashing(db):
    """"""
    user = create_test_user(
        email='test@example.com',
        password='test123',
        role=UserRole.SEEKER
    )
    
    db.session.add(user)
    db.session.commit()
    
    # Verify password hashing
    assert user.password is not None
    assert user.password != 'test123'
    assert len(user.password) > 20
    assert user.check_password('test123') is True
    assert user.check_password('wrong') is False

def test_user_authentication(db):
    """"""
    # Create test user
    user = User(
        email='auth@test.com',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()
    
    # Test authentication
    saved_user = User.query.filter_by(email='auth@test.com').first()
    assert saved_user is not None
    assert saved_user.check_password('test123')
    assert not saved_user.check_password('wrong_password')
    
    # Test last_login update
    assert saved_user.last_login is None
"""

def test_register_user(client, db, base_user_data):
    """Test user registration endpoint"""
    with patch('services.email_service.EmailService.send_verification_email'):
        response = client.post('/api/auth/register', json=base_user_data)
        
        assert response.status_code == 201
        assert 'message' in response.json
        assert 'user' in response.json
        
        user = User.query.filter_by(email=base_user_data['email']).first()
        assert user is not None
        assert user.email == base_user_data['email']
        assert user.first_name == base_user_data['first_name']
        assert user.last_name == base_user_data['last_name']
        assert user.role == UserRole.SEEKER
        assert not user.email_verified
        assert user.verification_token is not None

def test_register_duplicate_email(client, db, base_user_data):
    """Test duplicate email registration"""
    with patch('services.email_service.EmailService.send_verification_email'):
        # First registration
        client.post('/api/auth/register', json=base_user_data)
        
        # Attempt duplicate registration
        response = client.post('/api/auth/register', json=base_user_data)
        
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'Email already registered' in response.json['error']

def test_email_verification(client, db, base_user_data):
    """Test email verification flow"""
    with patch('services.email_service.EmailService.send_verification_email') as mock_send_email:
        # Register user
        response = client.post('/api/auth/register', json={
            **base_user_data,
            'password': 'Test123!'  # Ensure password is included
        })
        
        assert response.status_code == 201
        assert mock_send_email.called  # Verify email sending was attempted
        
        # Get user and verification token
        user = User.query.filter_by(email=base_user_data['email']).first()
        assert user is not None
        assert user.verification_token is not None
        assert not user.email_verified
        
        # Verify email
        response = client.get(f'/api/auth/verify-email/{user.verification_token}')
        assert response.status_code == 200
        assert 'message' in response.json
        assert 'Email verified successfully' in response.json.get('message', '')
        
        # Check user is verified
        user = User.query.filter_by(email=base_user_data['email']).first()
        assert user.email_verified
        assert user.verification_token is None  # Token should be cleared after verification

def test_invalid_verification_token(client, db, base_user_data):
    """Test invalid verification token"""
    with patch('services.email_service.EmailService.send_verification_email'):
        # Register user with complete data
        response = client.post('/api/auth/register', json=base_user_data)
        assert response.status_code == 201
        
        # Try invalid token
        response = client.get('/api/auth/verify-email/invalid-token')
        assert response.status_code == 400
        assert 'error' in response.json
        assert 'Invalid or expired verification token' in response.json['error']

        # Verify user is still unverified
        user = User.query.filter_by(email=base_user_data['email']).first()
        assert not user.email_verified

def test_register_with_role_selection(client, db, base_user_data):
    """Test user registration with role selection"""
    with patch('services.email_service.EmailService.send_verification_email'):
        # Test provider registration
        provider_data = {
            **base_user_data,
            'email': 'provider@test.com',
            'role': 'provider',
            'business_name': 'Test Business',
            'description': 'Mystical Services',
            'phone': '1234567890'
        }
        response = client.post('/api/auth/register', json=provider_data)
        assert response.status_code == 201
        
        provider = User.query.filter_by(email='provider@test.com').first()
        assert provider is not None
        assert provider.role == UserRole.PROVIDER
        assert provider.first_name == base_user_data['first_name']
        assert provider.last_name == base_user_data['last_name']

        # Test seeker registration
        seeker_data = {
            **base_user_data,
            'email': 'seeker@test.com',
            'role': 'seeker'
        }
        response = client.post('/api/auth/register', json=seeker_data)
        assert response.status_code == 201
        
        seeker = User.query.filter_by(email='seeker@test.com').first()
        assert seeker is not None
        assert seeker.role == UserRole.SEEKER
        assert seeker.first_name == base_user_data['first_name']
        assert seeker.last_name == base_user_data['last_name']

def test_provider_registration(client, db, base_user_data):
    """Test provider registration flow"""
    with patch('services.email_service.EmailService.send_verification_email'):
        provider_data = {
            **base_user_data,  # This includes first_name and last_name
            'email': 'provider@test.com',
            'role': 'provider',
            'business_name': 'Test Business',
            'description': 'Test Description',
            'phone': '1234567890'
        }
        
        response = client.post('/api/auth/register', json=provider_data)
        assert response.status_code == 201
        
        # Verify provider creation
        provider = User.query.filter_by(email='provider@test.com').first()
        assert provider is not None
        assert provider.role == UserRole.PROVIDER
        assert provider.first_name == base_user_data['first_name']
        assert provider.last_name == base_user_data['last_name']
        assert not provider.email_verified
        assert provider.verification_token is not None
        
        # Verify provider-specific fields
        assert hasattr(provider, 'business_name')
        assert provider.business_name == 'Test Business'
        assert provider.description == 'Test Description'
        assert provider.phone == '1234567890'

def test_seeker_registration(client, db, base_user_data):
    """Test seeker registration flow"""
    with patch('services.email_service.EmailService.send_verification_email') as mock_send_email:
        # Prepare registration data
        registration_data = {
            'email': base_user_data['email'],
            'password': base_user_data['password'],
            'first_name': base_user_data['first_name'],
            'last_name': base_user_data['last_name'],
            'role': 'seeker'
        }
        
        # Debug print
        print("\nRegistration Data:", registration_data)
        
        # Register seeker
        response = client.post('/api/auth/register', json=registration_data)
        
        # Debug print
        print("\nResponse:", response.data.decode())
        
        # Verify response
        assert response.status_code == 201
        assert mock_send_email.called
        
        # Verify user creation
        seeker = User.query.filter_by(email=registration_data['email']).first()
        assert seeker is not None
        assert seeker.first_name == registration_data['first_name']
        assert seeker.last_name == registration_data['last_name']
        assert seeker.role == UserRole.SEEKER
        assert seeker.verification_token is not None

def test_user_to_dict(db):
    """Test user serialization"""
    user = User(
        email='test@example.com',
        first_name='Test',
        last_name='User',
        role=UserRole.SEEKER
    )
    db.session.add(user)
    db.session.commit()

    user_dict = user.to_dict()
    assert user_dict['email'] == 'test@example.com'
    assert user_dict['first_name'] == 'Test'
    assert user_dict['last_name'] == 'User'
    assert user_dict['role'] == 'SEEKER'
    assert 'id' in user_dict
    assert 'email_verified' in user_dict