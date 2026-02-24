from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.conf import settings
from . import runQuery as db
from datetime import date

# Create your views here
def index(request):
    if not request.session.get('authstatus'):
        return redirect('/AUTH')
    checl,output = db.runQuery("SELECT * FROM DDFMDATA ORDER BY date DESC")
    parms = {'username': request.session.get('username'), 'password': request.session.get('password'),
    'dept': request.session.get('dept'),
    'usertype': request.session.get('usertype'),
    'err': "NO",
    'msg' : False,
    'output' : output
    }
    return render(request, 'DDFM/DDFM.html',parms)

def POST(request):
    if not request.session.get('authstatus'):
        return redirect('/AUTH')
    try:    
        postData = request.POST
        postInfo = postData['postData']
        username = request.session.get('username')
        a,b = db.runQuery(f"SELECT id FROM ddfmdata ORDER BY id DESC LIMIT 1")
        newId = 0
        if a and len(b) < 1:
            newId = 1
        elif a:
            newId = int(b[0][0]) + 1
        else:
            raise Exception("Internal error")
        
        today = date.today()
        formatted_date = today.strftime("%Y/%m/%d")
        check,outp = db.runQuery(f"INSERT INTO DDFMDATA VALUES('{newId}','{username}','{postInfo}','{formatted_date}')")
        checl,output = db.runQuery("SELECT * FROM DDFMDATA ORDER BY date DESC")
        parms = {'username': request.session.get('username'), 'password': request.session.get('password'),
        'dept': request.session.get('dept'),
        'usertype': request.session.get('usertype'),
        'err': "NO",
        'msg' : True,
        'output' : output
        }
        return render(request, 'DDFM/DDFM.html',parms)
    except Exception as e:
        parms = {'username': request.session.get('username'), 'password': request.session.get('password'),
        'dept': request.session.get('dept'),
        'usertype': request.session.get('usertype'),
        'err': True,
        'msg' : True,
        'output' : output
        }
        return render(request, 'DDFM/DDFM.html')
