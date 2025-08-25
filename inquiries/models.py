from django.db import models
from properties.models import Property
# Create your models here.

class Inquiry(models.Model):
    property = models.ForeignKey(Property,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    message =  models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    
