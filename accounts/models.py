from django.db import models
from django.contrib.auth.models import User 
# Create your models here.

class Profile(models.Model):
    ROLE_CHOICES=[
        ('buyer','Buyer'),
        ('seller','Seller')
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    profile_picture = models.ImageField(upload_to='profile_pics/',null=True,blank=True)
    date_joined = models.DateField(auto_now_add=True)
