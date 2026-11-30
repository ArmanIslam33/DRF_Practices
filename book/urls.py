from django.urls import path
from .views import *

urlpatterns = [
    path('book_list/',BookListView.as_view(),name='book_list_view'),
    path('book_detail/<int:pk>/',BookDetailView.as_view(),name='book_detail_view'),
]
