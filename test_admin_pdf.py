import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'detection.settings')
django.setup()

from core.views import download_report_pdf
from django.test import RequestFactory, Client
from django.contrib.auth.models import User
from core.models import MedicalReport

# Use Django's test client which handles middleware properly
client = Client()

# Create a staff user if none exists
staff_user = User.objects.filter(is_staff=True).first()
if not staff_user:
    staff_user = User.objects.create_superuser('admin', 'admin@test.com', 'password')

# Force login the staff user (bypass authentication)
from django.test import override_settings
with override_settings(DEBUG=True):
    client.force_login(staff_user)

# Try to call the function with a valid report ID
try:
    report = MedicalReport.objects.first()
    if report:
        # Use the client to make a request to the URL
        response = client.get(f'/admin/download/report/{report.id}/pdf/', follow=False)  # Don't follow redirects
        print('Function executed successfully')
        print(f'Response status: {response.status_code}')
        print(f'Content type: {response.get("Content-Type")}')
        if response.status_code == 302:
            print(f'Redirect location: {response.get("Location")}')
        elif response.status_code != 200:
            print(f'Response content: {response.content[:500]}')  # First 500 chars
    else:
        print('No medical reports found in database')
except Exception as e:
    print(f'Error calling function: {e}')
    import traceback
    traceback.print_exc()
