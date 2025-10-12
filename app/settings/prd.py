from .base import *
from prettyconf import config

DEBUG = False
SECRET_KEY = config("SECRET_KEY")
ALLOWED_HOSTS = ["*"]

# CORS config
CORS_ALLOWED_ORIGINS = config("CORS_ALLOWED_ORIGINS", default=[]).split(",")

# HTTPS config
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
