from datetime import datetime, timedelta
from sqlalchemy import text
from models import db

class RateLimitEntry(db.Model):
    __tablename__ = 'rate_limits'
    
    key = db.Column(db.String(255), primary_key=True)
    hits = db.Column(db.Integer, default=1)
    reset_at = db.Column(db.DateTime(timezone=True))

    @staticmethod
    def create_or_update(key, period):
        now = datetime.utcnow()
        entry = RateLimitEntry.query.get(key)
        
        if entry and entry.reset_at > now:
            entry.hits += 1
        else:
            entry = RateLimitEntry(
                key=key,
                hits=1,
                reset_at=now + timedelta(seconds=period)
            )
            
        return entry

class HighScaleRateLimiter:
    def __init__(self, app=None):
        self.app = app
        self.cache = {}  # In-memory cache
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        with app.app_context():
            db.create_all()

    def check_limit(self, key, limit, period):
        now = datetime.utcnow()
        
        # Check in-memory cache first
        if key in self.cache:
            cached = self.cache[key]
            if cached['reset_at'] > now:
                cached['hits'] += 1
                return cached['hits'] <= limit
            del self.cache[key]
        
        try:
            # Database operation with error handling
            entry = RateLimitEntry.create_or_update(key, period)
            hit_count = entry.hits
            
            db.session.add(entry)
            db.session.commit()
            
            # Update cache
            self.cache[key] = {
                'hits': hit_count,
                'reset_at': entry.reset_at
            }
            
            return hit_count <= limit
        except Exception as e:
            # Fallback to memory-only rate limiting if database fails
            self.cache[key] = {
                'hits': 1,
                'reset_at': now + timedelta(seconds=period)
            }
            return True