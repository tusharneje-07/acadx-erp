from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
    path('',views.index,name='DDFM-INDEX'),
    path('POST',views.POST,name='DDFM-INDEX'),
    ]