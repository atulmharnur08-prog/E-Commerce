from django.urls import path
from .views import *

urlpatterns = [
    path('create/', create_order),
    path('all/', get_orders),
]