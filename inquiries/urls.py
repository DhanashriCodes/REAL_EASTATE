from django.urls import path
from .import views

urlpatterns = [
    path('inquiryForm/',views.inquiryForm),
    path('create_inq/',views.createInquiry),
    path('get_inq/<int:inquiry_id>/',views.getInquiry)
]