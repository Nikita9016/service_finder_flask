from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    role = db.Column(db.String(50))   
    location = db.Column(db.String(100))
    provider = db.relationship('ServiceProvider', backref='user', uselist=False)

class ServiceProvider(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    service_type = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    experience = db.Column(db.Integer)
    verified = db.Column(db.Boolean, default=False)
    id_proof = db.Column(db.String(200))   

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    provider_id = db.Column(db.Integer, db.ForeignKey('service_provider.id'))
    status = db.Column(db.String(50), default="Pending")
