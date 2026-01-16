import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Flask
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
    SESSION_TYPE = 'filesystem'

    # Google OAuth
    GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
    GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET')

    # OAuth Scopes
    SCOPES = [
        'openid',
        'https://www.googleapis.com/auth/userinfo.email',
        'https://www.googleapis.com/auth/userinfo.profile',
        'https://www.googleapis.com/auth/gmail.readonly',
    ]

    # OpenAI
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

    # App URL
    APP_URL = os.getenv('APP_URL', 'http://localhost:5000')

    # Gmail API settings
    MAX_EMAILS_TO_FETCH = 500  # Limit for testing, increase as needed
