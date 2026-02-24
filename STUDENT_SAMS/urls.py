from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='STUDENT_SAMS_INDEX'),
    path('MONTH_SELECT',views.MONTH_SELECT,name='STUDENT_SAMS_INDEX'),
]