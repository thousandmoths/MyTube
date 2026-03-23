import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = 'sqlite:////app/data/videos.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'static/videos'
    MAX_CONTENT_LENGTH = 500 * 1024 * 1024  # 500MB max file size
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'changeme')
    APP_NAME = os.environ.get('APP_NAME', 'MyTube')
    BASE_URL = os.environ.get('BASE_URL', 'http://localhost:8080')
    INTERNAL_PORT = int(os.environ.get('INTERNAL_PORT', 5000))
