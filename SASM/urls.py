from django.contrib import admin
from django.urls import path,include
from . import views

app_name = 'SASM'
urlpatterns = [
    path('',views.index,name='SASM-index'),
    path('DFORMAT',views.DFORMAT,name='SASM-DFORMAT'),
    path('FORMAT',views.FORMAT,name='SASM-Form1'),
    path('SELECT_STUDENT',views.SELECT_STUDENT,name='SASM-Form2'),
    path('FILLMARKS',views.FILLMARKS,name='SASM-Form3'),
    path('EXCEL_EXPORT',views.EXCEL_EXPORT,name='SASM-ExportExcel'),
    path('FILLD5ORK5',views.FILLD5ORK5,name='SASM-FILLD5'),
    path('REGISTER_SUBJECT',views.REGISTER_SUBJECT,name='SASM-REGISTER_SUBJECT'),
    path('SUBJECT_FILL',views.SUBJECT_FILL,name='SASM-SUBJECT_FILL'),
    path('SHEETSYNC',views.SHEETSYNC,name='SASM-SHEETSYNC'),
    path('UPDATESHEETSYNC',views.UPDATESHEETSYNC,name='SASM-UPDATESHEETSYNC'),
    path('UPDATEFORMATBYEXCEL/',views.UPDATEFORMATBYEXCEL,name='UPDATEFORMATBYEXCEL'),
    path('SHOW_REGISTERED_SUBJECT',views.SHOW_REGISTERED_SUBJECT,name='SHOW_REGISTERED_SUBJECT'),
    path('DELETE_SUBJECT_FORMAT/',views.DELETE_SUBJECT_FORMAT,name='DELETE_SUBJECT_FORMAT'),
]