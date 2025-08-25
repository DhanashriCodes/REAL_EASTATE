from django.shortcuts import render
from .models import Inquiry
from .serializers import InquirySerializer
from .forms import InquiryForm
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from django.http import HttpRequest,HttpResponse,JsonResponse
# Create your views here.

def inquiryForm(request):
    if request.method == 'POST':
        inquiry_form =InquiryForm(request.POST)

        if inquiry_form.is_valid():
            inquiry = inquiry_form.save()
            return JsonResponse({
                'status':'success',
                'message':'Inquiry Successfully!!',
                'inquiry':InquirySerializer(inquiry).data
            })
        else:
            return JsonResponse({
                'status':'error',
                'message':'Inquriy does not register!',
                'errors': inquiry_form.errors
            })
    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!!'
    },status=405)



@csrf_exempt
def createInquiry(request):
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            try:
                inquiry = form.save()
                return JsonResponse({
                    'status':'success',
                    'message':'Inquiry created successfully!!',
                    'inquiry': InquirySerializer(inquiry).data
                })
            except IntegrityError as error:
                return JsonResponse ({
                    'status':'error',
                    'message':'Database error'+str(error)
                })
        return JsonResponse({
            'status':'errror',
            'message':'Validation error!',
            'error':form.errors
        })
    

    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!'
    },status=405)

def getInquiry(reuqtest,inquiry_id):
    if reuqtest.method == 'GET':
        try:
            inquiry = Inquiry.objects.get(id=inquiry_id)
            return JsonResponse({
                'status':'success',
                'inquiry':InquirySerializer(inquiry).data
            })
        except inquiry.DoesNotExist:
            return JsonResponse({
                'status':'error',
                'message':'Inquiry not found!'
            },status=404)

    return JsonResponse({
        'status':'error',
        'message':'Invalid request method!!'
    },status=405)