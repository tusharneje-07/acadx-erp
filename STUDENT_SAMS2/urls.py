from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    # Main Menue Dashboard
    path('',views.STUDENT_SAMS2,name='STUDENT_SAMS2'),
]