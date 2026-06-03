import pytest
from services.email_service import EmailService

def test_email_service_initialization(app):
    """Test email service configuration"""
    email_service = EmailService()
    email_service.init_app(app)
    
    assert email_service.smtp_server == app.config['SMTP_SERVER']
    assert email_service.smtp_port == app.config['SMTP_PORT']
    assert email_service.smtp_user == app.config['SMTP_USER']
    assert email_service.smtp_pass == app.config['SMTP_PASS']