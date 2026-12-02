from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('student.urls')),
    path('', include('book.urls')),
    path('', include('course_generic.urls')),
    path('', include('product_viewsets_.urls')),
]
