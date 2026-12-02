from django.urls import path
from .views import *

urlpatterns = [
    path('course_list/',CourseListCreateView.as_view(),name='course_list'),
    path('course_create/',CourseListView.as_view(),name='course_create'),
    path('course_get/<int:pk>/',CourseRetrieveView.as_view(),name='course_get'),
    path('course_update/<int:pk>/',CourseUpdateView.as_view(),name='course_update'),
    path('course_del/<int:pk>/',CourseDeleteView.as_view(),name='course_del'),
    path('course_get_del/<int:pk>/',CourseGetDeleteView.as_view(),name='course_get_del'),
    path('course_get_update/<int:pk>/',CourseGetUpdateView.as_view(),name='course_get_update'),
    path('course_detail/<int:pk>/',CourseDetailView.as_view(),name='course_detail'),
]
