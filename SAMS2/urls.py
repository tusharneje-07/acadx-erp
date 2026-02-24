from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    # Main Menue Dashboard
    path('',views.DASHBOARD,name='DASHBOARD'),
    path('WEEKLY_REPORT/',views.WEEKLY_REPORT,name='WEEKLY_REPORT'),
    path('GENERATE/',views.GENERATE,name='GENERATE'),

    # Main Menue Attendance 
    # --> Day Attendance
    path('DAY_ATTENDANCE/',views.DAY_ATTENDANCE,name='DAY_ATTENDANCE'),
    path('DAY_ATTENDANCE_FETCH/',views.DAY_ATTENDANCE_FETCH,name='DAY_ATTENDANCE_FETCH'),

    # --> Attendance Sheet 
    path('ATTENDANCE_SHEET/',views.ATTENDANCE_SHEET,name='ATTENDANCE_SHEET'),

    # --> Low Attendance
    path('LOW_ATTENDANCE/',views.LOW_ATTENDANCE,name='LOW_ATTENDANCE'),

    # Subject Attendance
    path('SUBJECT_ATTENDANCE/',views.SUBJECT_ATTENDANCE,name='SUBJECT_ATTENDANCE'),

    
]