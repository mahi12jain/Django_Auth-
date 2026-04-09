from django.shortcuts import render
from .models import product
from .serializers import ProductSerializer
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated 
# Create your views here.

class ProductListCreateView(generics.ListCreateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


