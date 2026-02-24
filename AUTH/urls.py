from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.chooseProfile,name='chooseProfile'),
    path('ACADX_LOGIN',views.login,name='ACADX_LOGIN'),
    path('login',views.login,name='AUTH_login'),
    path('forgetpassword',views.forgetpassword,name='AUTH_forgetpassword'),
    path('signup',views.signup,name='AUTH_signup'),
    path('authuser',views.authuser,name='Authentication'),
    path('resetPassword',views.resetPassword,name='ResetPassword'),
    
]