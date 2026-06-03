from flask_socketio import SocketIO, emit, join_room, leave_room
from models import db, Notification, Message, ChatRoom, User
from enum import Enum
from datetime import datetime

def get_current_user_id():
    # Placeholder implementation, replace with actual logic to get the current user ID
    return 1

socketio = SocketIO()

class WebSocketService:
    @staticmethod
    @socketio.on('connect')
    def handle_connect():
        user_id = get_current_user_id()
        join_room(f'user_{user_id}')

    @staticmethod
    def send_notification(user_id, notification_type, data):
        room = f'user_{user_id}'
        emit('notification', {
            'type': notification_type,
            'data': data
        }, room=room)

class ChatService:
    @staticmethod
    @socketio.on('join_chat')
    def handle_join(data):
        room = f"chat_{data['room_id']}"
        join_room(room)
        emit('status', {'msg': 'joined room'}, room=room)

    @staticmethod
    @socketio.on('message')
    def handle_message(data):
        message = Message(
            sender_id=data['sender_id'],
            room_id=data['room_id'],
            content=data['message'],
            created_at=datetime.utcnow()
        )
        db.session.add(message)
        db.session.commit()
        
        room = f"chat_{data['room_id']}"
        emit('message', message.to_dict(), room=room)