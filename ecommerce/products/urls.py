from django.urls import path
from .views import *

urlpatterns = [
    path('create/', create_product),
    path('all/', get_products),
    path('single/<int:pk>/', get_product),
    path('update/<int:pk>/', update_product),
    path('delete/<int:pk>/', delete_product),
]