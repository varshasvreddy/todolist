from django.urls import path
from .views import *

urlpatterns=[
    path('',home,name='home'),
    path('add/',add,name='add'),
    path('completed/',completed,name='completed'),
    path('trash/',trash,name='trash'),
    path('about/',about,name='about')
]