from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='STUDENT_SASM'),
    path('SELECT_STUDENT_SASM',views.SELECT_STUDENT_SASM,name='SELECT_STUDENT_SASM'),
]