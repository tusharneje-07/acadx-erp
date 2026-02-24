from django.shortcuts import render
from django.contrib.sessions.models import Session
from django.shortcuts import render,redirect
import os
# Create your views here.
def index(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    try:
        sessions = Session.objects.all()
        for session in sessions:
            session_data = session.get_decoded()
            keys_to_delete = [key for key in session_data.keys() if key.startswith(sec_key)]
            if keys_to_delete:
                for key in keys_to_delete:
                    del session_data[key]
                session.session_data = Session.objects.encode(session_data)
                session.save()
    except Exception as e:
        request.session['authstatus'] = False
    response = render(request, 'LOGOUT/index.html',{'version':os.getenv('ACADX_VERSION', '1.3.1')})
    response.set_cookie('acadx_sec_key', sec_key, httponly=True, max_age=0)
    return response

def LOGOUT_OPERATION(request):
    return redirect('/')



