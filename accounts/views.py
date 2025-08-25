from django.shortcuts import render
from .models import Profile
from .forms import UserLoginForm,UserPasswordResetForm,UserProfileForm,UserRegistrationForm,UsersSetPasswordForm
from .serializers import ProfileSerializer
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.tokens import default_token_generator
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from django.contrib.auth.models import User
from django.http import HttpRequest,HttpResponse,JsonResponse
from django.contrib.auth.decorators import login_required
from .utils import generate_jwt
import json
# Create your views here.


# @csrf_exempt
# def user_Form(request):
#     if request.method == 'POST':
#         print('METHOD:', request.method)
#         user_form = UserRegistrationForm(request.POST)
#         if user_form.is_valid() :
#             try:
#                 user = user_form.save()
#                 login(request, user)
#                 return JsonResponse({
#                     'status': 'successful',
#                     'message': 'Registration successful!!',
#                     'user': ProfileSerializer(user)
#                 })
#             except IntegrityError as error:
#                 return JsonResponse({
#                     'message': 'Database error!! ' + str(error)
#                 }, status=400)
#         else:
#             errors = {}
#             if user_form.errors:
#                 errors.update(user_form.errors)
#             return JsonResponse({
#                 'status': 'error',
#                 'message': 'Validation failed',
#                 'error': errors
#             }, status=400)
    
#     return JsonResponse({
#         'status':'error',
#         'message':'Invalid request method!!'
#     },status=405)


@csrf_exempt
def register(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body.decode())  # read JSON from Postman

            username = data.get("username")
            email = data.get("email")
            password = data.get("password")
            password2 = data.get("password2")
            phone = data.get("phone")
            role = data.get("role", "buyer")  # default role

            # validations
            if not username or not email or not password or not password2:
                return JsonResponse({"message": "All fields required"}, status=400)
            if password != password2:
                return JsonResponse({"message": "Passwords do not match"}, status=400)
            if User.objects.filter(username=username).exists():
                return JsonResponse({"message": "Username already exists"}, status=400)

            # create user
            user = User.objects.create_user(username=username, email=email, password=password)
            # create profile
            profile = Profile.objects.create(user=user, phone=phone, role=role)

            login(request, user)  # optional

            return JsonResponse({
                "status": "success",
                "user": {"id": user.id, "username": user.username, "email": user.email},
                "profile": {"id": profile.id, "phone": profile.phone, "role": profile.role}
            }, status=201)

        except Exception as e:
            return JsonResponse({"message": str(e)}, status=400)

    return JsonResponse({"message": "Only POST allowed"}, status=405)

@csrf_exempt
def handleUser_login_form(request):
    if request.method == 'POST':
        print("RAW POST:", request.body)
        print("POST DATA:", request.POST)

        form = UserLoginForm(request, data=request.POST)
        
        if form.is_valid():
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=email, password=password)

            if user is not None:
                login(request, user)
                token = generate_jwt(user)
                return JsonResponse({
                    'message': 'User exist!!',
                    'token': token,
                    'user':ProfileSerializer(user)
                }, status=200)
            else:
                return JsonResponse({
                    'status': 'error',
                    'message': 'Invalid credentials'
                }, status=401)
        else:
            print("FORM ERRORS:", form.errors)  
            return JsonResponse({
                'status': 'error',
                'message': 'Form Invalid',
                'errors': form.errors.get_json_data()
            }, status=401)
    
    return JsonResponse({'message': 'Invalid method!'}, status=400)


    
@login_required
def user_logout(request):    
    if request.method == 'POST':
        logout(request)
        return JsonResponse({
            'message':'Logout successful'
        },status=405)
    return JsonResponse(
        {
            'status':'error',
            'message':'Invalid request method'
        },status=405
    )

def password_reset_request(request):
    if request.method == 'POST':
        form = UserPasswordResetForm(request.POST) 
        if form.is_valid():
            return JsonResponse({
                'status':'success',
                'message':'Password reset email sent '
            })    
        return JsonResponse({
            'status':'error',
            'message':'Validation is failed'
        },status=400)

    return JsonResponse({
        'status':'error',
        'message':'Inavlid method request'
    },status=405)   


def password_reset_confirm(request,uidb64,token):
    if request.method == 'POST':
        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = Profile.objects.get(pk=uid)
        except(TypeError,ValueError,OverflowError,Profile.DoesNotExist):
            user=None

        if user is not None and default_token_generator.check_token(user,token):
            return JsonResponse({
                'status':'error',
                'message':'Invalid reset link'
            },status=400)
        
        return JsonResponse({
            'status':'error',
            'message':'Invalid request method'
        },status=405)
    

    
def check_email_availablity(request):
    if request.method == 'GET':
        email = request.GET.get('email',None)
        if email:
            exists = Profile.objects.filter(email__iexact=email).exists()
            return JsonResponse({
                'status':'success',
                'available':not exists
            })
        return JsonResponse({
            'status':'error',
            'message':'Email parameter missing'
        },status=400)
    return JsonResponse({
        'status':'error',
        'message':'Invalid request method'
    },status=405)


def check_phone_availbility(request):
    if request.method == 'GET':
        phone = request.GET.get('phone')
        if phone:
            exists= Profile.objects.filter(phone__iexact=phone).exists()
            return JsonResponse({
                'status':'success',
                'available': not exists
            })
        return JsonResponse({
            'status':'error',
            'message': 'Phone parameter missing'
        },status=400)
    
    return JsonResponse({
        'status':'error',
        'message':'Invalid request method'
    },status=405)


