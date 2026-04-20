from django.urls import path
from .views import *

urlpatterns = [
    path('add/', add_to_cart),
    path('all/', get_cart),
]