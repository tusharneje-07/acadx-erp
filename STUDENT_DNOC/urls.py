from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='STUDENT_DNCO'),
    path('SELECT_SEM',views.SELECT_SEM,name='SELECT_SEM'),
]