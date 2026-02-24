from django.shortcuts import render, redirect
# from . import runQuery as db
from .utils import generate_captcha
import random
import string
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from django.core.cache import cache
from django.http import HttpResponse, JsonResponse
import os
import json
from django.conf import settings
import pymysql
import datetime
import hashlib

# Create your views here.
def readJSON(filename, key):
    file_path = os.path.join(settings.BASE_DIR, 'Data', filename)
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            file_content = data[key]
            return file_content
    except FileNotFoundError:
        return "File Not Found"

class DatabaseOperations():
    def __init__(self, dbname):
        self.dbname = dbname.lower()

    def getDBInfo(self):
        return self.dbname

    def runQuery(self, query):
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=self.dbname,
            )
            cursor = connection.cursor()
            cursor.execute(query)
            SUCCESS_STATUS = True
            return True, cursor.fetchall()
        except Exception as e:
            SUCCESS_STATUS = False
            return False, e
        finally:
            connection.commit()
            cursor.close()

def index(request):
    params = {
        'e_state': False,
        'e': "NO ERROR",
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, r'STUDENT_LOGIN/index.html', params)



def captcha_image(request):
    buffer, text = generate_captcha()
    request.session['captchaText'] = text
    cache.set('captcha_text', text, timeout=300)
    return HttpResponse(buffer, content_type='image/png')


def captcha_form_view(request):
    if request.method == 'POST':
        input_captcha = request.POST.get('captcha')
        stored_captcha = cache.get('captcha_text')

        if input_captcha == stored_captcha:
            # Correct CAPTCHA entered
            return HttpResponseRedirect('/success/')
        else:
            # Incorrect CAPTCHA entered
            error_message = 'Invalid CAPTCHA'
            return render(request, 'captcha_form.html', {'error_message': error_message,'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),})

    # If GET request or initial form display
    return render(request, 'captcha_form.html',{'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),})


def success_view(request):
    return HttpResponse("Form submitted successfully!")


def generate_captcha():
    # Generate random text
    letters = string.ascii_uppercase + string.digits
    text = ''.join(random.choice(letters) for i in range(6))

    # Create an image with white background
    image = Image.new('RGB', (150, 50), (255, 255, 255))
    draw = ImageDraw.Draw(image)

    # Load a font
    try:
        # Try to load a TTF font
        font = ImageFont.truetype("arial.ttf", 35)
    except IOError:
        # Fall back to default font if TTF is not available
        font = ImageFont.load_default()

    # Draw the text on the image
    for i in range(5):
        draw.text((25 * i + 10, 5), text[i], font=font, fill=(0, 0, 0))

    # Add noise in the form of random points
    for _ in range(250):
        x = random.randint(0, 150)
        y = random.randint(0, 50)
        draw.point((x, y), fill=(0, 0, 0))

    # Add random lines
    # for _ in range(3):
    #     start_point = (random.randint(0, 150), random.randint(0, 50))
    #     end_point = (random.randint(0, 150), random.randint(0, 50))
    #     draw.line([start_point, end_point], fill=(0, 0, 0), width=2)

    start_point = (5, 25)
    end_point = (145, 25)
    draw.line([start_point, end_point], fill=(
        0, 0, 0), width=random.randint(2, 3))

    # Save the image to a byte buffer
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)

    return buffer, text


def RESET_STUDENT_PASSWORD(request):
    parms = {
        'err': True,
        'first': True,
        'msg': 'Enter Propper Credentials!',
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, r'STUDENT_LOGIN/RESENT_STD_PASS.html',parms)


def GET_STUDENT_PASSWORD(request):
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    raw_body = request.body.decode('utf-8')
    data = json.loads(raw_body)
    a, b = db.runQuery(
        f"SELECT NAME,PASSWORD FROM student_login_data WHERE USERNAME = '{data['username']}'")
    if (len(b) > 0):
        if b[0][1] == '1577':
            name = ''
            for i in str(b[0][0]).split(' '):
                name += i.lower().capitalize() + ' '
            return JsonResponse({'state': True, 'msg': f"{name[:-1]}, You Can Change Your Password!"})
        else:
            name = ''
            for i in str(b[0][0]).split(' '):
                name += i.lower().capitalize() + ' '
            return JsonResponse({'state': False, 'msg': f"{name[:-1]}, Password for this account has already been changed!"})
    return JsonResponse({'state': False, 'msg': "Provide a Correct Username!"})


def RESET_PASS(request):
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    username = request.POST.get('username')
    password = request.POST.get('password')
    repassword = request.POST.get('repassword')
    if password == repassword and not username == '':
        a, b = db.runQuery(
            f"UPDATE student_login_data SET PASSWORD = '{password}' WHERE USERNAME = '{username}'")
        if a:
            parms = {
                'err': False,
                'first': False,
                'msg': 'Password Reset Successfully Go to Login!',
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, r'STUDENT_LOGIN/RESENT_STD_PASS.html', parms)

        else:
            parms = {
                'err': True,
                'first': False,
                'msg': 'Error While Resetting Password Please Try Again!',
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, r'STUDENT_LOGIN/RESENT_STD_PASS.html', parms)

    return render(request, r'STUDENT_LOGIN/RESENT_STD_PASS.html',{'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),})


def submit_form(request):
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    data = request.session.get('captchaText')
    captcha = request.POST['captcha']
    username = request.POST.get('username')
    password = request.POST.get('password')
    try:
        if True:
            try:
                if len(username) < 0:
                    raise Exception('Enter Propper Username.')
                a, b = db.runQuery(
                    f"SELECT CLASS,NAME FROM student_login_data WHERE USERNAME = '{username}' and PASSWORD = '{password}'")
                if a:
                    if len(b) == 0:
                        raise Exception("Student is Not Registered!")
                    
                    current_timestamp = str(datetime.datetime.now()) + f"{username}_STD_USER"
                    sec_key = hashlib.sha256(current_timestamp.encode()).hexdigest()
                    
                    request.session[f'{sec_key}_SDUSER'] = username
                    request.session[f'{sec_key}_SDLOGIN'] = a
                    request.session[f'{sec_key}_SDCLASS'] = b[0][0]
                    request.session[f'{sec_key}_SDNAME'] = b[0][1]
                    request.session[f'{sec_key}_SDAUTH'] = True
                    
                    
                    std_name = str(b[0][1]).strip()
                    each = std_name.split(' ')
                    final_name = []
                    for i in each:
                        final_name.append(i.capitalize())
                    final_name = " ".join(final_name)
                    request.session[f'{sec_key}_final_name'] = final_name
                    params = {
                        'std_name': final_name,
                        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
                    }
                    response = redirect('STUDENT_HOME')
                    response.set_cookie('acadx_sec_key', sec_key, httponly=True, max_age=3600)
                    return response
                    
            except Exception as e:
                params = {
                    'e_state': True,
                    'e': e,
                    'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
                }
                return render(request, r'STUDENT_LOGIN/index.html', params)
        else:
            params = {
                'e_state': True,
                'e': "Invalid captcha.",
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, r'STUDENT_LOGIN/index.html', params)
    except Exception as e:
        params = {
            'e_state': False,
            'e': "Invalid Login Request.",
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, r'STUDENT_LOGIN/index.html', params)


def STUDENT_HOME(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if request.session.get(f'{sec_key}_SDAUTH'):
        params = {
            'std_name': request.session.get(f'{sec_key}_final_name'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, r'STUDENT_LOGIN/STUDENT_HOME.html', params)
    else:
        return redirect('/STUDENT_LOGIN')