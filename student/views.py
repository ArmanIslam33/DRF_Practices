from django.shortcuts import render
from django.http import HttpResponse
from .models import StudentModel
from student.serializers import StudentSerializer

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
def home_page(req):
    
    return HttpResponse('Home Page')


@api_view(['GET','POST'])
def student_list_view(request):
    
    if request.method == "GET":
        students_data = StudentModel.objects.all()
        serializer = StudentSerializer(students_data,many=True)
        return Response({
            'success' : True,
            'message' : 'All Datas Got Successfully',
            'datas' : serializer.data
        })
    
    elif request.method == "POST":
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success' : True,
                'message' : 'Datas Created Successfully',
                'data' : serializer.data
            },status=status.HTTP_201_CREATED)
            
        return Response({
            'success' : False,
            'message' : 'Invalid Credentials',
            'data' : serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET','DELETE','PUT','PATCH'])
def student_detail_view(request,id):
    
    try:
        student_data = StudentModel.objects.get(id=id)
    except StudentModel.DoesNotExist:
        return Response({
            'success' : False,
            'message' : 'No Data Found',
        },status=status.HTTP_404_NOT_FOUND) 
    
    if request.method == "GET":
        serializer = StudentSerializer(student_data)
        return Response({
            'success' : True,
            'message' : 'Datas Get Successfully',
            'data' : serializer.data
        })
        
    elif request.method == "PUT":
        serializer = StudentSerializer(student_data,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success' : True,
                'message' : 'Datas Updated Successfully',
                'data' : serializer.data
            },status=status.HTTP_200_OK)
    
        return Response({
            'success' : False,
            'message' : 'Invalid Credentials',
            'data' : serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method == "PATCH":
        serializer = StudentSerializer(student_data,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success' : True,
                'message' : 'Datas Updated Successfully',
                'data' : serializer.data
            },status=status.HTTP_201_CREATED)
    
        return Response({
            'success' : False,
            'message' : 'Invalid Credentials',
            'data' : serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == "DELETE":
        student_data.delete()
        return Response({
            "success": True,
            'messge': "Data deleted successfully!"
        },status=status.HTTP_204_NO_CONTENT)