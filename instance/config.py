import os

# Database configuration
SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:postgres@localhost:5432/marketplace'
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key')