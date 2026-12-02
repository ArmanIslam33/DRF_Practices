from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .serializers import ProductSerializer
from .models import ProductModel

# Create your views here.

class ProductViewsets(ModelViewSet):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializer
