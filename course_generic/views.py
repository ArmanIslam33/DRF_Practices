from django.shortcuts import render
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView,ListCreateAPIView, RetrieveDestroyAPIView,RetrieveUpdateAPIView,RetrieveUpdateDestroyAPIView
from .models import CourseModel
from .serializers import CourseSerializer

# Create your views here.

# Create only
class CourseListView(CreateAPIView):
    queryset = CourseModel.objects.all()
    serializer_class = CourseSerializer
    

# Retrieve by pk 
class CourseRetrieveView(RetrieveAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    
# Update only 
class CourseUpdateView(UpdateAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    
# Delete only 
class CourseDeleteView(DestroyAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    
    
# Create and Retrieve    
class CourseListCreateView(ListCreateAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    
# Retrieve and delete
class CourseGetDeleteView(RetrieveDestroyAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    
# Retrieve and Update
class CourseGetUpdateView(RetrieveUpdateAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
    

    
# Create and Retrieve    
class CourseDetailView(RetrieveUpdateDestroyAPIView):
    queryset = CourseModel.objects.all()
    serializer_class= CourseSerializer
