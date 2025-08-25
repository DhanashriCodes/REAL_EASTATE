from .models import Inquiry
from rest_framework import serializers


class InquirySerializer(serializers.ModelSerializer):
        property = serializers.StringRelatedField()

        class Meta:
                model = Inquiry
                fields = ['id','property','name','email','phone','message','created_at']