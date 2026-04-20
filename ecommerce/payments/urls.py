from django.urls import path
from .views import *

urlpatterns = [
    path('create/', create_payment),
    path('all/', get_payments),
    path('single/<int:pk>/', get_payment),
    path('update/<int:pk>/', update_payment),
    path('delete/<int:pk>/', delete_payment),
]