import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'postgresql://postgres:postgres@localhost/marketplace')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Email settings
    FROM_EMAIL = os.getenv('FROM_EMAIL')
    BASE_URL = os.getenv('BASE_URL')
    
    # Redis settings
    REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
    REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
    REDIS_DB = int(os.getenv('REDIS_DB', 0))

    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 100,
        'max_overflow': 10,
        'pool_timeout': 30,
        'pool_recycle': 1800,
    }

    # Mail Settings
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'sandbox.smtp.mailtrap.io')
    MAIL_PORT = int(os.getenv('MAIL_PORT', 2525))
    MAIL_USERNAME = os.getenv('MAIL_USERNAME', '1d876cf8a3e2e8')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', 'cc00d20e7415ee')
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_DEFAULT_SENDER = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@mailtrap.io')

    FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://localhost:3000')

class TestConfig(Config):
    """Test configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres@localhost/marketplace_test'
    WTF_CSRF_ENABLED = False