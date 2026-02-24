import pymysql
from django.http import HttpResponse
from django.shortcuts import render,redirect
from . import dbConnection as DB
from . import checkActivation as clientActivation
from django.conf import settings
import os
import json
import hashlib
import datetime
import pymysql

flag = 1

def readJSON(filename,key):
    file_path = os.path.join(settings.BASE_DIR, 'Data', filename)
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            file_content = data[key]
            return file_content
    except FileNotFoundError:
        return "File Not Found"

def login(request):
    request.session['authstatus'] = False
    if request.session.get('CLIENT_ACTIVATION'):
        parms = {
            'databases' : readJSON('acadx.json','database'),
            'priority' : readJSON('acadx.json','priority_database'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

        }
        return render(request,"AUTH/login.html",parms)
    else:
        parms = {
            'data' : request.session.get('INACTIVE'),
            'version' : request.session.get('VERSION'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

        }
        return render(request,"AUTH/INACTIVE.html",parms)

def chooseProfile(request):
    if request.session.get('CLIENT_ACTIVATION'):
        return render(request,"AUTH/PROFILE.html",{'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
})
    else:
        return redirect('/')

def forgetpassword(request):
    parms = {
        'msg' : 'Enter Propper Data.!',
        'reset' : False,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request,"AUTH/forgetpassword.html",parms)

def resetPassword(request):
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            database='erp_core'
        )

        cursor = connection.cursor()

        username = request.POST.get('username')
        oldpass = request.POST.get('oldpass')
        newpass1 = request.POST.get('newpass1')
        newpass2 = request.POST.get('newpass2')
        cursor.execute(f"SELECT password FROM prlhodfala WHERE username = '{username}'")
        checkPass = cursor.fetchall()[0][0]
        if oldpass == checkPass:
            if newpass1 == newpass2:
                cursor.execute(f"UPDATE prlhodfala SET PASSWORD = '{newpass1}' WHERE USERNAME = '{username}'")
                connection.commit()
                parms = {
                    'msg' : 'Password Reset! Go to Login!',
                    'reset' : True,
                    'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
                }
                return render(request,"AUTH/forgetpassword.html",parms)
            cursor.close()
            parms = {
                    'msg' : 'Enter Correct Password Ensure that Current Password Does Not Match New Password!',
                    'reset' : True,
                    'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
                }
            return render(request,"AUTH/forgetpassword.html",parms)
    except Exception as e:
        parms = {
                    'msg' : 'Enter Correct Password Ensure that Current Password Does Not Match New Password!',
                    'reset' : False,
                    'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
                }
        return render(request,"AUTH/forgetpassword.html",parms)
        

def signup(request):
    return render(request,"AUTH/signup.html",{'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),})
    

def authuser(request):
    db = request.POST.get('database')
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            database=db,
        )

        cursor = connection.cursor()

        uname = request.POST.get('username')
        passw = str(request.POST.get('password'))+"ACADX_BY_TN"
        passw = hashlib.sha256(passw.encode()).hexdigest()
        
        
        current_timestamp = str(datetime.datetime.now())
        sec_key = hashlib.sha256(current_timestamp.encode()).hexdigest()
        response = redirect('/HOME/')
        response.set_cookie('acadx_sec_key', sec_key, httponly=True, max_age=30*24*60*60)
        query = "Select * from prlhodfala where username=%s and password=%s"
        cursor.execute(query, (uname, passw))
        rows = cursor.fetchall()
        UID = rows[0][0]
        if UID[4:7] == "HOD":
            usertype, dept, username = UID[4:7], UID[7:9], UID[9:]
        else:
            usertype, dept, username = UID[4:6], UID[6:8], UID[8:]
        request.session[f'{sec_key}_username'] = UID
        new_string = ''.join(username.split())
        username = new_string
        
        request.session[f'{sec_key}_username'] = username
        request.session[f'{sec_key}_dept'] = dept
        request.session[f'{sec_key}_usertype'] = usertype
        request.session[f'{sec_key}_database'] = db
        request.session[f'{sec_key}_authstatus'] = True;
        cursor.close()
        
        return response
            
    except Exception as e:
        print("----------------------------------------------->",e)
        request.session['authstatus'] = False
        parms = {
            'databases' : readJSON('acadx.json','database'),
            'error': "true",
            'priority' : readJSON('acadx.json','priority_database'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        cursor.close()
        return render(request,"AUTH/login.html",parms)
        
            