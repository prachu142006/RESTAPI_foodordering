
from rest_framework import serializers
from .models import FoodEntity

class FoodEntitySerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodEntity
        fields = '__all__'
