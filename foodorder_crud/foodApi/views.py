from django.shortcuts import render
from rest_framework import viewsets
from .models import FoodEntity
from .serializers import FoodEntitySerializer

class FoodViewSet(viewsets.ModelViewSet):

    queryset = FoodEntity.objects.all()
    serializer_class = FoodEntitySerializer
