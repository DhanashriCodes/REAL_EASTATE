from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Property(models.Model):
    PROPERTY_TYPES= [
        ('house','House'),
        ('apartment','apartment'),
        ('land','land'),
        ('villa','Villa')
    ]

    title = models.CharField(max_length=100)
    description = models.TextField(max_length=500)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    location = models.CharField(max_length=200)
    property_type = models.CharField(max_length=100,choices=PROPERTY_TYPES)
    image =  models.ImageField(upload_to='property_image/',blank=True,null=True)
    listed_by = models.ForeignKey(User, on_delete=models.CASCADE) #seller
    date_posted = models.DateTimeField(auto_now_add=True)
