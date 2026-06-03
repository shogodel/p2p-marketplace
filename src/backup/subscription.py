from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Subscription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('provider_profile.id'))
    name = db.Column(db.String(100))
    description = db.Column(db.Text)
    duration = db.Column(db.Integer)  # days
    price = db.Column(db.Float)
    features = db.Column(db.JSON)
    max_sessions = db.Column(db.Integer)
    is_active = db.Column(db.Boolean, default=True)