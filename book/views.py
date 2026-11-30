from django.shortcuts import render
from .models import BookModel
from .serializers import BookSerializer

from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response

# Create your views here.

class BookListView(APIView):
    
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
            'message' : 'Invalid Data',
            'errors': serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
        
        

class BookDetailView(APIView):
    
    def get(self, request, pk):
        try:
            book_data = BookModel.objects.get(pk=pk)
        except BookModel.DoesNotExist:
            return Response({
                "success": False,
                "message": "Invalid Credential"
            },status=status.HTTP_404_NOT_FOUND)
            
        serializer = BookSerializer(book_data)
        return Response({
            'success' : True,
            'message' : 'Datas Get Successfully',
            'data' : serializer.data
        },status=status.HTTP_200_OK)
    
    
    def put(self,request,pk):
        try:
            book_data = BookModel.objects.get(pk=pk)
        except BookModel.DoesNotExist:
            return Response({
                "success": False,
                "message": "Invalid Credential"
            },status=status.HTTP_404_NOT_FOUND)
            
        serializer = BookSerializer(book_data,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "message": "Data Updated Successfully!",
                "data": serializer.data
            },status=status.HTTP_200_OK)
        return Response({
            "success": False,
            "message": "Invalid data!",
            'errors': serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
        
            
    def patch(self,request,pk):
        
        try:
            book_data = BookModel.objects.get(pk=pk)
        except BookModel.DoesNotExist:
            return Response({
                "success": False,
                "message": "Invalid Credential"
            },status=status.HTTP_404_NOT_FOUND)
            
        serializer = BookSerializer(book_data,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "message": "Data Updated Successfully!",
                "data": serializer.data
            },status=status.HTTP_200_OK)
        return Response({
            "success": False,
            "message": "Invalid data!",
            'errors': serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
        
    
    def delete(self,request,pk):
        try:
            book_data = BookModel.objects.get(pk=pk)
        except BookModel.DoesNotExist:
            return Response({
                "success": False,
                "message": "Invalid Credential"
            },status=status.HTTP_404_NOT_FOUND)
        book_data.delete()
        return Response({
            "success": True,
            'messge': "Data deleted successfully!"
        },status=status.HTTP_103_EARLY_HINTS)
        
            
        
        
               
