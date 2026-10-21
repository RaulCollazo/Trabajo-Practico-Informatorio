import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

DJANGO_ENV = os.getenv('DJANGO_ENV', 'development')

if DJANGO_ENV == 'production':
    from .production import *
else:
    from .local import *
