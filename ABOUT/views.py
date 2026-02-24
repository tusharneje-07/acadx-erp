from django.shortcuts import render
from django.shortcuts import render, redirect
import os
# Create your views here.
def index(request):
    return render(request, 'ABOUT/about.html',{'web':os.getenv('WEB_SITE','#')})