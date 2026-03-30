import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'detection.settings')
django.setup()

from core.views import download_prediction_pdf_admin
from django.test import RequestFactory
from django.contrib.auth.models import User
from core.models import Prediction

# Create a mock request
factory = RequestFactory()

# Create a staff user if none exists
staff_user = User.objects.filter(is_staff=True).first()
if not staff_user:
    staff_user = User.objects.create_superuser('admin', 'admin@test.com', 'password')

# Try to call the function with a valid prediction ID
try:
    prediction = Prediction.objects.first()
    if prediction:
        # Create a request object
        request = factory.get(f'/admin/download/prediction/{prediction.id}/pdf/')
        request.user = staff_user

        # Call the function
        response = download_prediction_pdf_admin(request, prediction.id)
        print('Function executed successfully')
        print(f'Response status: {response.status_code}')
        print(f'Content type: {response.get("Content-Type")}')
        print(f'Content-Disposition: {response.get("Content-Disposition")}')
    else:
        print('No predictions found in database')
except Exception as e:
    print(f'Error calling function: {e}')
    import traceback
    traceback.print_exc()
