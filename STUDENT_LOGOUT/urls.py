from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.STUDENT_LOGOUT,name='STUDENT_LOGOUT'),
]