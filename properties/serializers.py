from .models import Property
from rest_framework import serializers

class PropertySerialzier(serializers.ModelSerializer):
    listed_by = serializers.StringRelatedField()
    

    class Meta:
        model = Property
        fields = ['id','title','description','price','location','property_type','image','date_posted','listed_by']