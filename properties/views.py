from django.shortcuts import render
from django.shortcuts import render
from .models import Property
from .serializers import PropertySerialzier
from .forms import PropertyForm
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from django.http import HttpRequest,HttpResponse,JsonResponse
# Create your views here.


def propertyForm(request):
    if request.method == 'POST':
        property_form = PropertyForm(request.POST,request.FILES)
        if property_form.is_valid():
            try:
                property= property_form.save()
                return JsonResponse({
                    'status':'success',
                    'message':'Property Successfully!!',
                    'property':PropertySerialzier(property).data
                })
            except IntegrityError as error:
                return JsonResponse({
                    'status':'error',
                    'messsage':'Database error'+str(error)
                })
        return JsonResponse({
            'status':'error',
            'message':'Validation error!'
        })
    
    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!!'
    },status=405)

@csrf_exempt
def createProperty(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES)

        if form.is_valid():
            try:
                property= form.save()
                return JsonResponse({
                    'status':'success',
                    'message':'Property created successfully!!',
                    'property':PropertySerialzier(property).data
                })
            except IntegrityError as error:
                return JsonResponse({
                    'status':'error',
                    'message':'Database error'+str(error)
                })
        return JsonResponse({
            'status':'error',
            'message':'Validation error'
        })
    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!!'
    },status=405)

def getProperty(request, property_id):
    if request.method == 'GET':
        try:
            property = Property.objects.get(id=property_id)
            return JsonResponse({
                'status':'success',
                'property':PropertySerialzier(property).data
            })
        except Property.DoesNotExist:
            return JsonResponse({
                'status':'error',
                'message':'Property not found!'
            },status=404)

    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!'
    },status=405)    
            
