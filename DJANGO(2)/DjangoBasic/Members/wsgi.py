
import os
from django.core.wsgi import get_wsgi_application

# Set project settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Members.settings')

# Create WSGI application
application = get_wsgi_application()
