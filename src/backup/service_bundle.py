from . import db

class ServiceBundle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('provider_profile.id'))
    name = db.Column(db.String(100))
    description = db.Column(db.Text)
    services = db.Column(db.JSON)  # Array of service IDs
    price = db.Column(db.Float)
    discount = db.Column(db.Float, default=0)  # Percentage
    duration = db.Column(db.Integer)  # In minutes