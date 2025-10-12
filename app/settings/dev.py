from .base import *

DEBUG = True
ALLOWED_HOSTS = ["*"]

# CORS config
CORS_ALLOW_ALL_ORIGINS = True

# Apps to use on development
INSTALLED_APPS += ["debug_toolbar"]

# Middleware to use on development
MIDDLEWARE += ["debug_toolbar.middleware.DebugToolbarMiddleware"]

# Internal IPs to use on development
INTERNAL_IPS = ["127.0.0.1"]
