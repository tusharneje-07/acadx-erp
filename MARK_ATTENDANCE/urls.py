from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
    path('',views.SELECT_CLASS,name='SELECT_CLASS'),
    path('MARK_STUDENT_ATTENDANCE/',views.MARK_STUDENT_ATTENDANCE,name='MARK_STUDENT_ATTENDANCE'),
    path('CHECK_CLASS_AVIALABILITY/',views.CHECK_CLASS_AVIALABILITY,name='CHECK_CLASS_AVIALABILITY'),
    path('MARKING_ATTENDACE/',views.MARKING_ATTENDACE,name='MARKING_ATTENDACE'),
    path('LOG/',views.LOG,name='LOG'),
    path('LOGOUT/',views.LOGOUT,name='LOGOUT'),
]