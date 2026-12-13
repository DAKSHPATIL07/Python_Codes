
import os
from django.core.asgi import get_asgi_application

# Set project settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Members.settings')

# Create ASGI application
application = get_asgi_application()
