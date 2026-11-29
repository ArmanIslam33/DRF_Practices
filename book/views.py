from django.shortcuts import render
from .models import *
from .serializers import BookSerializer

from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

# Create your views here.

class book_list_view(APIView):
    
    def get(self, request):
        book_data = BookModel.objects.all()
        serializer = BookSerializer(book_data,many=True)
        return Response({
            'success' : True,
            'message' : 'All Datas Got Successfully',
            'datas' : serializer.data
        },status=status.HTTP_200_OK)
        
    
    def post(self,request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success' : True,
                'message' : 'Datas created Successfully',
                'datas' : serializer.data
            },status=status.HTTP_201_CREATED)
        return Response({
            'success' : False,
            'message' : 'Invalid credentials',
        },status=status.HTTP_400_BAD_REQUEST)
