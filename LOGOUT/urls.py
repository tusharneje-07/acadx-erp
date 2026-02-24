from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index_LOGOUT'),
    path('LOGOUT_OPERATION',views.LOGOUT_OPERATION,name='LOGOUT_OPERATION'),
]