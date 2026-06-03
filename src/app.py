from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from flask_mail import Mail
import logging
from logging.handlers import RotatingFileHandler
import os
from models import db, User, UserRole
from config import Config
from routes.auth import bp as auth_bp
from services.email_service import email_service

def create_app(config_object=Config):
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config_object)
    
    # Initialize Flask extensions
    mail = Mail(app)
    db.init_app(app)
    jwt = JWTManager(app)
    
    # Setup CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:3000"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "supports_credentials": True,
            "expose_headers": ["Content-Type"]
        }
    })
    
    # Setup logging
    if not os.path.exists('logs'):
        os.mkdir('logs')
    file_handler = RotatingFileHandler('logs/marketplace.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.DEBUG)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.DEBUG)
    
    # Initialize email service within app context
    with app.app_context():
        email_service.init_app(app)
        app.logger.info('Email service initialized')
        app.logger.info(f'Mail server: {app.config["MAIL_SERVER"]}')
        app.logger.info(f'Mail port: {app.config["MAIL_PORT"]}')
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({"error": "Internal server error"}), 500
    
    return app

# Create an application instance
app = create_app()

if __name__ == '__main__':
    app.run(debug=True)