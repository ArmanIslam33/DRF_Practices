from django.urls import path
from .views import *

urlpatterns = [
    path('', home_page, name='home_page'),
    path('student_list/', student_list_view, name='student_list_view'),
    path('student_detail/<str:id>/', student_detail_view, name='student_detail_view'),
]
