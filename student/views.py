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