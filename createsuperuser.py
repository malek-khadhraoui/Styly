import os
import django
User.objects.filter(username='admin').delete()
# Set up the Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

# Look here: fixed the function name!
from django.contrib.auth import get_user_model

User = get_user_model()

# Credentials you want for production admin access
username = 'styly.admin'  
email = 'hayfafatnassi0@gmail.com'
password = 'Styly.Tunisia2026!'

if not User.objects.filter(username=username).exists():
    print(f"Creating superuser for {username}...")
    User.objects.create_superuser(username=username, email=email, password=password)
    print("Superuser created successfully!")
else:
    print(f"Superuser '{username}' already exists. Skipping.")