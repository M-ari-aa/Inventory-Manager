from django.urls import path
from .views import *

urlpatterns = [
    path('',home, name='home'),
    path('api/items/',create_item, name='create_item'),
]


