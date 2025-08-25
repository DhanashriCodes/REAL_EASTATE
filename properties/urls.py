from django.urls import path
from .import views
urlpatterns = [
    path('propertyForm/',views.propertyForm),
    path('create_property/',views.createProperty),
    path('get_property/<int:property_id>/',views.getProperty)
]