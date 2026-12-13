#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py shell -c "from django.contrib.auth.models import User; from accounts.models import UserProfile; u, _ = User.objects.get_or_create(username='nksharmaiitd@gmail.com', defaults={'email': 'nksharmaiitd@gmail.com'}); u.email = 'nksharmaiitd@gmail.com'; u.first_name = 'Dr. Naresh Kumar'; u.last_name = 'Sharma'; u.is_staff = True; u.is_superuser = True; u.set_password('Jssem@2026'); u.save(); p, _ = UserProfile.objects.get_or_create(user=u); p.role = 'editor'; p.affiliation = 'Assistant Professor'; p.whatsapp_number = '+91-9079224454'; p.save()"