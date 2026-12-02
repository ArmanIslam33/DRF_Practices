from django.urls import path, include
from .views import ProductViewsets
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('product',ProductViewsets,basename='product')


urlpatterns = [
    path('',include(router.urls))
]
