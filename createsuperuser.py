import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# Delete old admin user first
User.objects.filter(username='admin').delete()

username = 'styly.admin'
email = 'hayfafatnassi0@gmail.com'
password = 'Styly.Tunisia2026!'

if not User.objects.filter(username=username).exists():
    print(f"Creating superuser for {username}...")
    User.objects.create_superuser(username=username, email=email, password=password)
    print("Superuser created successfully!")
else:
    print(f"Superuser '{username}' already exists. Skipping.")