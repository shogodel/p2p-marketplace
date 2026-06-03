import os
import logging
from flask import current_app
from flask_mail import Mail, Message
from jinja2 import Environment, FileSystemLoader
from contextlib import contextmanager

mail = Mail()

class EmailService:
    def __init__(self, app=None):
        self.logger = logging.getLogger(__name__)
        self.template_env = None
        self.app = None
        if app:
            self.init_app(app)

    def init_app(self, app):
        """Initialize the email service with the Flask app"""
        try:
            self.app = app
            # Initialize Flask-Mail
            mail.init_app(app)
            
            # Setup template environment with absolute path
            template_dir = os.path.join(app.root_path, 'templates', 'email')
            self.logger.debug(f"Template directory: {template_dir}")
            
            # Ensure template directory exists
            if not os.path.exists(template_dir):
                os.makedirs(template_dir)
                self.logger.info(f"Created template directory: {template_dir}")
            
            # Initialize template environment
            self.template_env = Environment(
                loader=FileSystemLoader(template_dir),
                autoescape=True
            )
            
            self.logger.info("Email service initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize email service: {str(e)}")
            raise

    @contextmanager
    def _app_context(self):
        """Ensure we're in an app context"""
        if self.app is None:
            raise ValueError("Email service not initialized with app")
        ctx = self.app.app_context()
        ctx.push()
        try:
            yield
        finally:
            ctx.pop()

    def send_verification_email(self, to_email, verification_token):
        """Send verification email to user"""
        try:
            if not self.template_env:
                raise ValueError("Email service not properly initialized")

            self.logger.debug(f"Attempting to send verification email to {to_email}")
            
            # Generate correct verification URL
            verification_url = f"{current_app.config['FRONTEND_URL']}/verify-email/{verification_token}"
            
            template = self.template_env.get_template('verify_email.html')
            html = template.render(verification_url=verification_url)

            msg = Message(
                'Verify your email address',
                sender=current_app.config['MAIL_DEFAULT_SENDER'],
                recipients=[to_email]
            )
            msg.html = html
            
            mail.send(msg)
            self.logger.info(f"Verification email sent successfully to {to_email}")
            
        except Exception as e:
            self.logger.error(f"Failed to send email: {str(e)}")
            raise

# Create singleton instance
email_service = EmailService()