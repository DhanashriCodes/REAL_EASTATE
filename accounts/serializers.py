from .models import Profile
from rest_framework import serializers
from django.core.serializers import serialize


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField() #s mainly used for relationships like ForeignKey, OneToOneField, or ManyToManyField.

    class Meta:
        model = Profile
        fields = ['id','user','phone','role','profile_picture']
