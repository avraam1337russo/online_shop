import os

from .settings import *

# SECURITY
DEBUG = os.environ.get('DEBUG')
#ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com', '45.89.111.125']
ALLOWED_HOSTS = [os.getenv("IP_SERVER"), 'localhost', '127.0.0.1', 'www.gekatashop.duckdns.org', 'gekatashop.duckdns.org']


# Для безопасности
SECRET_KEY = os.environ.get('SECRET_KEY')

# Database (PostgreSQL для продакшена)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': '5432',
    }
}

# Static files
STATIC_ROOT = '/var/www/fashion_store/fashion_store/staticfiles/'
MEDIA_ROOT = '/var/www/fashion_store/fashion_store/media/'

# HTTPS Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
# HSTS
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True


# CSRF trusted origins
CSRF_TRUSTED_ORIGINS = [
    f'https://{os.getenv("DOMAIN")}',
    f'https://{os.getenv("WWW_DOMAIN")}',
]
