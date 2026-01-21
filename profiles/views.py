from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import UserProfile
import json
from datetime import datetime, timezone


@csrf_exempt
def create_profile(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            # Idempotency Check: Check if user exists before writing
            if UserProfile.count(data['email']) > 0:
                return JsonResponse({'error': 'User already exists'}, status=400)

            # Write to DynamoDB via PynamoDB
            user = UserProfile(
                email=data['email'],
                full_name=data['full_name'],
                phone_number=data['phone_number'],
                created_at=datetime.now(timezone.utc)
            )
            user.save()

            return JsonResponse({'message': 'Profile created  successfully', 'email': user.email})

        except KeyError as e:
            return JsonResponse({'error': f'Missing field: {str(e)}'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

def get_profile(request, email):
    try:
        # Read from DyanoDB via PynamoDB
        user = UserProfile.get(email)
        return JsonResponse({
            'email': user.email,
            'full_name': user.full_name,
            'phone': user.phone_number,
            'created_at': user.created_at
        })
    except UserProfile.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)
