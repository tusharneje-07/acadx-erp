from django.http import HttpResponse
from django.shortcuts import render,redirect
import requests,os,json
def getNotification(url):
    try:
        # In Update of 2025.06.19, parameter URL is Deprecated, and uses "NOTIFICATION_URL" from .env instead.
        url = os.getenv('NOTIFICATION_URL', url)
        response = requests.get(url)
        response.raise_for_status()
        data = json.loads(response.text)
        all_alerts = data["in-app-alerts"]
        return all_alerts
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
    
def index(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.session.get(f'{sec_key}_authstatus'):
            notifications = getNotification("https://raw.githubusercontent.com/tusharneje-07/acadx-public/refs/heads/main/2025.06.19/notifications/in-app-alerts.json")
            parms = {'username' : request.session.get(f'{sec_key}_username'),'password': request.session.get(f'{sec_key}_password'),
            'type' : request.session.get(f'{sec_key}_usertype'),'notifications' : notifications,'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            if request.session['IS_MOB']:
                return render(request,'MOB_HOME.html',parms)
            else:
                return render(request,'DSK_HOME.html',parms)
                
    else:
        return redirect('/AUTH')
