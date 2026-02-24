from django.contrib import admin
from django.urls import path,include
from . import views

app_name = 'DNOC'
urlpatterns = [
    path('',views.index,name='DNOC-INDEX'),
    path('CLASS_SELECTED',views.CLASS_SELECTED,name='DNOC-CLASS_SELECTED'),
    path('UPDATESTATUSFA',views.UPDATESTATUSFA,name='DNOC-UPDATESTATUSFA'),
    path('ALLOWHALLTKT',views.ALLOWHALLTKT,name='DNOC-ALLOWHALLTKT'),
    path('GRANTHALLTKT',views.GRANTHALLTKT,name='DNOC-GRANTHALLTKT'),
    path('GETBACKSTUDENT',views.GETBACKSTUDENT,name='DNOC-GETBACKSTUDENT'),
    ]