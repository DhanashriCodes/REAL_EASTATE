from django.urls import path
from .import views

urlpatterns = [
    path("register/", views.register),
    path('login/',views.handleUser_login_form),
    path('logout/',views.user_logout),
    path('password-reset',views.password_reset_request),
    path('password-reset-confirm/<uidb64>/<token>/',views.password_reset_confirm),
    path('check-email/',views.check_email_availablity),
    path('check-phone/',views.check_phone_availbility),



]