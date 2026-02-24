from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from . import checkActivation as clientActivation
import os
from django.conf import settings
import json
import hashlib
from django.http import JsonResponse
import hashlib
import datetime,requests

def get_location_from_ip(ip):
    response = requests.get(f"https://ipinfo.io/{ip}/json?token=acd7b79273e12e")
    return response.json()

def index(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")
    data = get_location_from_ip(ip)
    
    if data:
        request.session['IP'] = ip
        request.session['LOCATION'] = data.get('city', 'Unknown') + ', ' + data.get('region', 'Unknown') + ', ' + data.get('country', 'Unknown')
    else:
        request.session['IP'] = ip
        request.session['LOCATION'] = 'Unknown Location'
    
    accessing = []
    accessing.append(data.get('country', 'Unknown'))
    
    finalip = data.get('ip', ip)
    patch = "*" * (len(finalip)//2)
    finalip = finalip[0:(len(finalip)//2)] + patch
    accessing.append(finalip)
    
    version = readJSON('config.json','C_VERSION')
    version = os.getenv('ACADX_VERSION', version)
    request.session['VERSION'] = version
    
    return render(request, "load.html",{'version':version, 'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'), 'accessing':accessing})



def readJSON(filename, key):
    file_path = os.path.join(settings.BASE_DIR, 'Data', filename)
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            file_content = data[key]
            return file_content
    except FileNotFoundError:
        return "File Not Found"


def VALIDATION(request):
    screen = request.POST['IS_MOB']
    if screen == "DSK":
        request.session['IS_MOB'] = False
    elif screen == "MOB":
        request.session['IS_MOB'] = True
    else:
        request.session['IS_MOB'] = False

    try:
        request.session['CLIENT_ACTIVATION'] = False
        localStatus = readJSON('config.json', "ACTIVATION_STATUS")
        if localStatus:
            C_ID = readJSON('config.json','C_ID')
            if clientActivation.isActive(C_ID):
                scheme = request.scheme
                host = request.get_host()
                full_path = request.get_full_path()
                full_url = f"{scheme}://{host}"
                if readJSON('config.json','PRODUCTION'):
                    clientActivation.updateClientIp(full_url,C_ID)
                request.session['CLIENT_ACTIVATION'] = True
                return redirect('/AUTH/')
            else:
                C_ID = readJSON('config.json','C_ID')
                request.session['INACTIVE'] = clientActivation.getInfo(C_ID)
                scheme = request.scheme
                host = request.get_host()
                full_path = request.get_full_path()
                full_url = f"{scheme}://{host}"
                if readJSON('config.json','PRODUCTION'):
                    clientActivation.updateClientIp(full_url,C_ID)
                parms = {
                    'data': request.session.get('INACTIVE'),
                    'version' : request.session.get('VERSION'),
                }
                return render(request, "AUTH/INACTIVE.html", parms)
        else:
            return render(request, 'SET_ACTIVATION.html')
    except:
        return redirect('/AUTH/')

def CHECK_ACTIVATION_STRING(request):
    a, b = clientActivation.matchActivationStatus(request.GET['stringVal'])
    request.session['CLIENT_INFO'] = b
    if a:
        res = {
            "STATUS": True,
            "C_ID": b[0],
            "C_NAME": b[1],
            "C_VERSION": b[6],
            "C_LICENSE": b[7],
            "C_VALIDTY": b[8],
        }

    else:
        res = {
            "STATUS": False,
        }

    return JsonResponse(res)


def writeJSON(filename, key, newdata):
    filename = os.path.join(settings.BASE_DIR, 'Data', filename)
    with open(filename, 'r') as file:
        data = json.load(file)

    data[key] = newdata
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)


def REGISTER_ACADX_CLIENT(request):
    username = request.POST['username']
    password = request.POST['password']
    activation = request.POST['activation']
    hashPass = hashlib.sha256(password.encode()).hexdigest()

    b = request.session.get('CLIENT_INFO')
    writeJSON('config.json', 'ACTIVATION_STATUS', True)
    writeJSON('config.json', 'ACTIVATION_STRING', activation)
    writeJSON('config.json', 'ADMIN_USERNAME', username)
    writeJSON('config.json', 'ADMIN_PASSWORD', hashPass)
    writeJSON('config.json', 'C_ID', b[0])
    writeJSON('config.json', 'C_NAME', b[1])
    writeJSON('config.json', 'C_LICENSE', b[7])
    writeJSON('config.json', 'C_VALIDTY', b[8])
    writeJSON('config.json', 'C_VERSION', b[6])
    writeJSON('config.json', 'dept', b[9])

    authorizer = request.POST['authorizer']
    clientActivation.fillClientInfo(authorizer, request.session.get('CLIENT_INFO'))
    return redirect('/')


def RESET_CONFIG(request):
    writeJSON('config.json', 'ACTIVATION_STATUS',False)
    return redirect('/')


def handling_404(request,exception):
    parms = {
        'code' : '404',
        'msg1' : "Oops! The page you're looking for doesn't exist.",
        'msg2' : '<b>OR,</b>',
        'msg3' : "Server may be overwhelmed. Please try again! Click on 'Reset' to start from the beginning.",
    }
    return render(request,'error.html',{})

def handling_403(request,exception):
    parms = {
        'code' : '403',
        'msg1' : "Oops! Access Denied. CSRF verification failed. Request aborted.",
        'msg2' : '<b>-</b>',
        'msg3' : "You do not have permission to view this page. Please contact the administrator for assistance. ",
    }
    return render(request,'error.html',parms)