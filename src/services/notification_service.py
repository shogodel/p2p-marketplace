from models import db, User, Notification
from enum import Enum
from flask_socketio import SocketIO
from threading import Thread
import smtplib
from email.mime.text import MIMEText
import logging
from datetime import datetime

socketio = SocketIO()

class NotificationType(Enum):
    BOOKING_CREATED = 'booking_created'
    BOOKING_CONFIRMED = 'booking_confirmed'
    BOOKING_CANCELLED = 'booking_cancelled'
    PAYMENT_RECEIVED = 'payment_received'
    MESSAGE_RECEIVED = 'message_received'
    SERVICE_UPDATED = 'service_updated'

class NotificationService:
    def __init__(self, app=None):
        self.app = app
        self.logger = logging.getLogger(__name__)
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        self.smtp_server = app.config.get('SMTP_SERVER')
        self.smtp_port = app.config.get('SMTP_PORT')
        self.smtp_username = app.config.get('SMTP_USERNAME')
        self.smtp_password = app.config.get('SMTP_PASSWORD')
        socketio.init_app(app)

    @staticmethod
    def send_notification(user_id, type, data, send_email=True, send_socket=True):
        try:
            # Create database notification
            notification = Notification(
                user_id=user_id,
                type=type.value,
                data=data,
                read=False,
                created_at=datetime.utcnow()
            )
            db.session.add(notification)
            db.session.commit()

            # Send real-time socket notification
            if send_socket:
                socketio.emit(
                    'notification',
                    {'type': type.value, 'data': data},
                    room=f'user_{user_id}'
                )

            # Send email notification
            if send_email:
                Thread(
                    target=NotificationService._send_email_notification,
                    args=(user_id, type, data)
                ).start()

            return notification

        except Exception as e:
            logging.error(f"Error sending notification: {str(e)}")
            db.session.rollback()
            raise

    @staticmethod
    def _send_email_notification(user_id, type, data):
        try:
            user = User.query.get(user_id)
            if not user or not user.email:
                return

            msg = MIMEText(NotificationService._get_email_template(type, data))
            msg['Subject'] = f'New {type.value.replace("_", " ").title()}'
            msg['From'] = 'noreply@marketplace.com'
            msg['To'] = user.email

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)

        except Exception as e:
            logging.error(f"Error sending email: {str(e)}")

    @staticmethod
    def _get_email_template(type, data):
        templates = {
            NotificationType.BOOKING_CREATED: 'New booking created for {service}',
            NotificationType.BOOKING_CONFIRMED: 'Your booking for {service} has been confirmed',
            NotificationType.BOOKING_CANCELLED: 'Booking for {service} has been cancelled',
            NotificationType.PAYMENT_RECEIVED: 'Payment of {amount} received for {service}',
            NotificationType.MESSAGE_RECEIVED: 'New message from {sender}',
            NotificationType.SERVICE_UPDATED: 'Service {service} has been updated'
        }
        return templates.get(type, 'New notification').format(**data)

    @staticmethod
    def mark_as_read(notification_id):
        notification = Notification.query.get_or_404(notification_id)
        notification.read = True
        notification.read_at = datetime.utcnow()
        db.session.commit()
        return notification

    @staticmethod
    def get_unread_notifications(user_id):
        return Notification.query.filter_by(
            user_id=user_id,
            read=False
        ).order_by(Notification.created_at.desc()).all()