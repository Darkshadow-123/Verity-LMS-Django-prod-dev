from .base import *

DEBUG = False

ALLOWED_HOSTS = [
    "api.yourdomain.com",
    "yourdomain.com",
]

CORS_ALLOWED_ORIGINS = [
    "https://app.yourdomain.com",
]

CSRF_TRUSTED_ORIGINS = [
    "https://app.yourdomain.com",
]

SESSION_COOKIE_SECURE = True

CSRF_COOKIE_SECURE = True

SECURE_SSL_REDIRECT = True

SECURE_HSTS_SECONDS = 31536000

SECURE_HSTS_INCLUDE_SUBDOMAINS = True

SECURE_HSTS_PRELOAD = True

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO",
    "https",
)

##Origin Security

SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

SECURE_REFERRER_POLICY = "same-origin"