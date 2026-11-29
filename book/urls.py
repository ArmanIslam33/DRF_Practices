from django.urls import path
from .views import *

urlpatterns = [
    path('book_list/',book_list_view.as_view(),name='book_list_view')
]
