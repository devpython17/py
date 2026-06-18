from pathlib import Path

# BASE_DIR points to the 'backend' folder (where manage.py lives)
BASE_DIR = Path(__file__).resolve().parent.parent

# Secret key used for cryptographic signing — change this in production
SECRET_KEY = 'django-insecure-change-this-secret-key-in-production-12345'

# Debug mode shows detailed error pages — set to False in production
DEBUG = True

# Which hostnames Django will serve — '*' means allow all (fine for local dev)
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    # Django's built-in apps
    'django.contrib.admin',       # Admin panel at /admin
    'django.contrib.auth',        # Built-in user authentication
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Third-party packages we installed
    'rest_framework',             # Django REST Framework — builds the API
    'rest_framework.authtoken',   # Token-based authentication (login tokens)
    'corsheaders',                # Allows React (localhost:3000) to talk to Django (localhost:8000)
    'drf_spectacular',            # Generates Swagger API documentation
    # Our own app
    'posts',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # Must be before CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'blog_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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

WSGI_APPLICATION = 'blog_project.wsgi.application'

# ---------------------------------------------------------------
# DATABASE — SQLite (no installation needed, perfect for development)
# Django automatically creates a file called db.sqlite3 in the backend folder
# To switch to PostgreSQL later: install psycopg2-binary and change ENGINE below
# ---------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ---------------------------------------------------------------
# TO SWITCH TO PostgreSQL LATER — replace the DATABASES block above with:
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': 'blogdb',
#         'USER': 'postgres',
#         'PASSWORD': 'yourpassword',
#         'HOST': 'localhost',
#         'PORT': '5432',
#     }
# }
# Then run: pip install psycopg2-binary
# ---------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------------------------------------------------------
# Django REST Framework configuration
# ---------------------------------------------------------------
REST_FRAMEWORK = {
    # How users prove who they are: by sending a Token in headers
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    # By default, anyone can read (GET), but must be logged in to write (POST/PUT/DELETE)
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    # Pagination: split results into pages of 5 posts each
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 5,
    # Tell DRF to use drf-spectacular for schema generation
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# ---------------------------------------------------------------
# CORS — Allow React (running on port 3000) to call our Django API
# ---------------------------------------------------------------
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',  # Vite dev server port
]
