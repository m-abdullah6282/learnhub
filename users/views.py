from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.contrib.auth import authenticate
import json
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


User = get_user_model()

@csrf_exempt
def register_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        role = data.get('role', 'student')
        
        if User.objects.filter(email=email).exists():
            return JsonResponse(
                {'error': 'Email already exists'},
                status=400
            )
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )
        
        return JsonResponse(
            {'message': 'User created successfully'},
            status=201
        )
    
    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    ) 
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        
        username = data.get('username')
        password = data.get('password')
        
        user = authenticate(
            request,
            username=username,
            password=password
        )
        
        if user is not None:
            return JsonResponse({
                'message': 'Login successful',
                'role': user.role
            }, status=200)
        
        return JsonResponse({
            'error': 'Invalid credentials'
        }, status=401)
    
    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    user = request.user
    return Response({
        'username': user.username,
        'email': user.email,
        'role': user.role,
        'is_approved': user.is_approved,
    })
