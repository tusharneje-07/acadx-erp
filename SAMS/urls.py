from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index_SAMS,name='index_SAMS'),
    path('filterdata',views.filterdata,name=''),
    path('PRINT_LETTER/',views.GENERATE_LETTERS,name='GENERATE_LETTERS'),
]