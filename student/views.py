from django.shortcuts import render
from django.http import HttpResponse
from .models import *
from student.serializers import StudentSerializer

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
def home_page(req):
    
    return HttpResponse('Home Page')


@api_view(['GET'])
def student_list_view(request):
    
    if request.method == "GET":
        students_data = studentModel.objects.all()
        serializer = StudentSerializer(students_data,many=True)
        return Response(serializer.data)
    

@api_view(['GET','DELETE'])
def student_detail_view(request,id):
    
    try:
        student_data = studentModel.objects.get(id=id)
    except studentModel.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND) 
    
    if request.method == "GET":
        serializer = StudentSerializer(student_data)
        return Response(serializer.data)
    
    elif request.method == "DELETE":
        student_data.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)