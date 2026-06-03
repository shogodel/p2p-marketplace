from functools import wraps
from flask import request, jsonify
from marshmallow import ValidationError
from .rate_limiter import HighScaleRateLimiter

def rate_limit(limit=100, period=3600):
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            limiter = HighScaleRateLimiter()
            key = f"{request.remote_addr}:{f.__name__}"
            if not limiter.check_limit(key, limit, period):
                return jsonify({"error": "Rate limit exceeded"}), 429
            return f(*args, **kwargs)
        return wrapped
    return decorator

def validate_json(schema):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            try:
                schema.load(request.json)
            except ValidationError as err:
                return jsonify({"errors": err.messages}), 400
            return f(*args, **kwargs)
        return decorated_function
    return decorator