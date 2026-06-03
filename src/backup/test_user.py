import pytest
from models import db, User, UserRole, UserProfile
from tests.factories import UserFactory

def test_create_user(db):
    """Test basic user creation"""
    user = User(
        email='test@example.com',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    db.session.add(user)
    db.session.commit()
    
    saved_user = User.query.first()
    assert saved_user is not None

def test_create_provider_user(db):
    """Test provider user creation"""
    provider = User(
        email='provider@example.com',
        role=UserRole.PROVIDER,
        provider_verified=True
    )
    provider.set_password('test123')
    db.session.add(provider)
    db.session.commit()
    
    saved_provider = User.query.filter_by(role=UserRole.PROVIDER).first()
    assert saved_provider is not None
    assert saved_provider.email == 'provider@example.com'
    assert saved_provider.provider_verified is True

def test_create_admin_user(db):
    """Test admin user creation"""
    admin = User(
        email='admin@example.com',
        role=UserRole.ADMIN,
        admin_permissions=['manage_users', 'manage_content']
    )
    admin.set_password('test123')
    db.session.add(admin)
    db.session.commit()
    
    saved_admin = User.query.filter_by(role=UserRole.ADMIN).first()
    assert saved_admin is not None
    assert saved_admin.admin_permissions == ['manage_users', 'manage_content']

def test_user_role_methods(db):
    """Test user role helper methods"""
    admin = User(email='admin@test.com', role=UserRole.ADMIN)
    provider = User(email='provider@test.com', role=UserRole.PROVIDER)
    seeker = User(email='seeker@test.com', role=UserRole.SEEKER)
    
    db.session.add_all([admin, provider, seeker])
    db.session.commit()
    
    # Test role checks
    assert admin.is_admin() is True
    assert provider.is_provider() is True
    assert seeker.role == UserRole.SEEKER
    
    # Test role-specific fields
    assert provider.provider_verified is False  # default value
    assert seeker.seeker_preferences is None  # default value
    assert admin.admin_permissions is None  # default value

def test_user_password_management(db):
    """Test password hashing and verification"""
    user = User(
        email='password@test.com',
        role=UserRole.SEEKER
    )
    user.set_password('test123')
    
    assert user.password != 'test123'  # password should be hashed
    assert user.check_password('test123') is True
    assert user.check_password('wrong') is False

def test_user_profile_creation(db):
    """Test user profile creation and relationship"""
    # Create a provider user
    provider = User(
        email='provider@test.com',
        role=UserRole.PROVIDER
    )
    provider.set_password('test123')
    
    # Create and associate profile
    profile = UserProfile(
        user=provider,
        display_name='Test Provider',
        practitioner_type='psychic',
        expertise_level='expert',
        traditions=['tarot', 'astrology'],
        rating=4.5
    )
    
    db.session.add(provider)
    db.session.add(profile)
    db.session.commit()
    
    # Test relationships
    saved_provider = User.query.filter_by(email='provider@test.com').first()
    assert saved_provider is not None
    assert saved_provider.profile is not None
    assert saved_provider.profile.display_name == 'Test Provider'
    assert saved_provider.profile.practitioner_type == 'psychic'
    assert saved_provider.profile.rating == 4.5

def test_create_user_profile(db):
    """Test user profile creation"""
    user = User(
        email='provider@example.com',
        role=UserRole.PROVIDER
    )
    db.session.add(user)
    db.session.commit()

    profile = UserProfile(
        user=user,
        display_name='Test Provider',
        practitioner_type='psychic'
    )
    db.session.add(profile)
    db.session.commit()

    assert user.profile is not None