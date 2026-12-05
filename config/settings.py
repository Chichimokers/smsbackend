"""
Django settings for SMS Rental Platform project.
"""

import os
from pathlib import Path
from datetime import timedelta
from decouple import config, Csv


def merge_cors_origins(base_origins, additional_origins):
    """Merge base origins with additional origins."""
    if isinstance(base_origins, str):
        base_list = base_origins.split(',')
    else:
        base_list = list(base_origins)
    
    all_origins = base_list + additional_origins
    return all_origins

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-this-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config('DEBUG', default=False, cast=bool)

ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1,smsrenta.com', cast=Csv())

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third party apps
    'rest_framework',
    'rest_framework_simplejwt',
    'rest_framework_simplejwt.token_blacklist',
    'corsheaders',
    
    # Local apps
    'apps.users',
    'apps.accounts',
    'apps.services',
    'apps.rentals',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': config('DB_ENGINE', default='django.db.backends.postgresql'),
        'NAME': config('DB_NAME', default='smsproject'),
        'USER': config('DB_USER', default='postgres'),
        'PASSWORD': config('DB_PASSWORD', default='postgres'),
        'HOST': config('DB_HOST', default='inventory.cloudns.be'),
        'PORT': config('DB_PORT', default='5432'),
    }
}

# Cache (Redis)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': config('CACHE_URL', default='redis://localhost:6379/1'),
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'es'
TIME_ZONE = 'America/Havana'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/api/v1/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Admin URL configuration - fix double slash issue
ADMIN_URL = 'api/v1/admin/'



# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom User Model
AUTH_USER_MODEL = 'users.User'

# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

# JWT Settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# CORS Settings
CORS_ALLOW_ALL_ORIGINS = DEBUG
CORS_ALLOWED_ORIGINS = config(
    'CORS_ALLOWED_ORIGINS',
    default='http://localhost:3000,http://127.0.0.1:3000',
    cast=Csv()
)
CORS_ALLOW_CREDENTIALS = True

# CSRF Trusted Origins (for admin and forms)
base_csrf_origins = config(
    'CSRF_TRUSTED_ORIGINS',
    default='https://inventory.cloudns.be,http://localhost:8000,http://127.0.0.1:8000,https://smsrenta.com',
    cast=Csv()
)

# Additional origins list for CSRF
additional_csrf_origins = [
    'https://inventory.cloudns.be/api/v1',
    'http://localhost:8000/api/v1', 
    'http://127.0.0.1:8000/api/v1',
]

# Merge CSRF origins
CSRF_TRUSTED_ORIGINS = merge_cors_origins(base_csrf_origins, additional_csrf_origins)

# DaisySMS API Configuration
DAISY_SMS_API_KEY = config('DAISY_SMS_API_KEY', default='')
DAISY_SMS_API_URL = config('DAISY_SMS_API_URL', default='https://daisysms.com/stubs/handler_api.php')

# ===== MOCK CONFIGURATION =====
MOCK_DAISY_SMS = config('MOCK_DAISY_SMS', default=True, cast=bool)

# Exchange Rate Configuration (Default value, actual stored in DB)
DEFAULT_EXCHANGE_RATE_CUP_PER_USD = config('DEFAULT_EXCHANGE_RATE_CUP_PER_USD', default=2400, cast=float)

# Cache timeout for services (5 minutes)
SERVICES_CACHE_TIMEOUT = 300

# Polling interval for SMS checking (in seconds)
SMS_POLLING_INTERVAL = 5

# Rental duration (in seconds)
# WhatsApp (wa) = 7 minutes = 420 seconds
# All other services = 420 seconds
RENTAL_DURATION_WHATSAPP_SECONDS = 420  # 7 minutes
RENTAL_DURATION_DEFAULT_SECONDS = 420   # 7 minutes

# ===== EMAIL CONFIGURATION =====
# For Gmail, use App Password (not regular password)
# Go to: Google Account > Security > 2-Step Verification > App passwords
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = config('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')  # App Password for Gmail
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='SMS Rental <noreply@smsrental.com>')

# Backend URL for verification links (the API server URL)
BACKEND_URL = config('BACKEND_URL', default='http://localhost:8000')

# Frontend URL (kept for future use)
FRONTEND_URL = config('FRONTEND_URL', default='http://localhost:3000')

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'apps': {
            'handlers': ['console'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}
