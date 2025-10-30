import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///servicefinder.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "secret-key"
    JWT_SECRET_KEY = "jwt-secret"
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
