from django.contrib import admin
from django.urls import path
from . import views
from .views import captcha_image, captcha_form_view, success_view

urlpatterns = [
    path('',views.index,name='STUDENT_LOGIN'),
    path('submit_form',views.submit_form,name='submit_form'),
    path('captcha-image/', captcha_image, name='captcha_image'), 
    path('RESET_STUDENT_PASSWORD/', views.RESET_STUDENT_PASSWORD, name='RESET_STUDENT_PASSWORD'), 
    path('GET_STUDENT_PASSWORD/', views.GET_STUDENT_PASSWORD, name='GET_STUDENT_PASSWORD'), 
    path('RESET_PASS', views.RESET_PASS, name='RESET_PASS'), 
    path('STUDENT_HOME', views.STUDENT_HOME, name='STUDENT_HOME'), 
    ]