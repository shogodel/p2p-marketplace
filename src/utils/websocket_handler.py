from flask_socketio import SocketIO, emit, join_room
from flask import request
from datetime import datetime

socketio = SocketIO()

class WebSocketHandler:
    def __init__(self, app=None):
        if app:
            self.init_app(app)

    def init_app(self, app):
        socketio.init_app(app, 
            async_mode='eventlet',
            message_queue='kafka://localhost:9092',
            cors_allowed_origins="*",
            max_http_buffer_size=10e6
        )

    @staticmethod
    @socketio.on('connect')
    def handle_connect():
        client_id = request.sid
        join_room(client_id)
        
    @staticmethod
    def broadcast_event(event_type, data, room=None):
        socketio.emit(event_type, data, room=room)