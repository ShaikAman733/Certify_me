import os
from datetime import timedelta

class Config:
    SECRET_KEY = 'super-secret-certifyme-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    REMEMBER_COOKIE_DURATION = timedelta(days=7)