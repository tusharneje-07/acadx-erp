"""
URL configuration for ACADX project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name='index'),
    path('VALIDATION',views.VALIDATION,name='loadAnimation'),
    path('CHECK_ACTIVATION_STRING',views.CHECK_ACTIVATION_STRING,name='CHECK_ACTIVATION_STRING'),
    path('REGISTER_ACADX_CLIENT',views.REGISTER_ACADX_CLIENT,name='REGISTER_ACADX_CLIENT'),
    path('RESET_CONFIG',views.RESET_CONFIG,name='RESET_CONFIG'),
    path('AUTH/',include('AUTH.urls'),name='AUTH_GateWay'),
    path('SAMS/',include('SAMS.urls'),name='SAMS_Gateway'),
    path('SAMS2/',include('SAMS2.urls'),name='SAMS2_Gateway'),
    path('HOME/',include('HOME.urls'),name='HOME_Gateway'),
    path('ABOUT/',include('ABOUT.urls'),name='ABOUT_Gateway'),
    path('LOGOUT/',include('LOGOUT.urls'),name='LOGOUT_Gateway'),
    path('SASM/',include('SASM.urls'),name='SASM_Gateway'),
    path('DNOC/',include('DNOC.urls'),name='DNOC_Gateway'),
    path('DDFM/',include('DDFM.urls'),name='DDFM_Gateway'),
    path('STUDENT_LOGIN/',include('STUDENT_LOGIN.urls'),name='STUDENT_LOGIN_Gateway'),
    path('STUDENT_DNOC/',include('STUDENT_DNOC.urls'),name='STUDENT_DNOC_Gateway'),
    path('STUDENT_SAMS/',include('STUDENT_SAMS.urls'),name='STUDENT_SAMS_Gateway'),
    path('STUDENT_SAMS2/',include('STUDENT_SAMS2.urls'),name='STUDENT_SAMS_Gateway'),
    path('STUDENT_SASM/',include('STUDENT_SASM.urls'),name='STUDENT_SASM_Gateway'),
    path('STUDENT_LOGOUT/',include('STUDENT_LOGOUT.urls'),name='STUDENT_SAMS_Gateway'),
    path('ACADX_ADMIN/',include('ACADX_ADMIN.urls'),name='ADMIN_Gateway'),
    path('MARK_ATTENDANCE/',include('MARK_ATTENDANCE.urls'),name='MARK_ATTENDANCE_Gateway'),
]


handler404 = "ACADX.views.handling_404"
handler403 = "ACADX.views.handling_403"