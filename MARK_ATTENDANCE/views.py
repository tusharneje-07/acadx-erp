from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.db import connection
import pymysql
import os
from django.conf import settings
import json
from datetime import datetime
import pymysql


class DatabaseOperations():
    def __init__(self,dbname):
        self.dbname = dbname.lower()

    def getDBInfo(self):
        return self.dbname

    def runQuery(self,query):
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
            return True,cursor.fetchall()
        except Exception as e:
            SUCCESS_STATUS = False
            return False,e
        finally:
            connection.commit()
            cursor.close()
        pass

db = ''

# Create your views here.
def SELECT_CLASS(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT')
    global db
    db = DatabaseOperations(request.session.get(f'{sec_key}_database')) # Change Here use Session Variable
    classes = readJSON('acadx.json','class')
    div = readJSON('acadx.json','division')
    nums = list(range(1,len(classes)+1))
    classadata = zip(classes,nums)
    parms = {
        "classadata" : classadata,
        "divs" : div,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, 'MARK_ATTENDANCE/SELECT_INFO.html',parms)


    # return render(request, 'MARK_ATTENDANCE/MARK_ATT.html')
    return redirect('/MARK_ATTENDANCE/')

def readJSON(filename,key):
    file_path = os.path.join(settings.BASE_DIR, 'Data', filename)
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            file_content = data[key]
            return file_content
    except FileNotFoundError:
        return "File Not Found"

def CHECK_CLASS_AVIALABILITY(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT')
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    print("=======================================================",request.session.get(f'{sec_key}_database'))
    dept = readJSON('config.json','dept')
    request.session[f'{sec_key}_dept'] = dept
    sem = request.GET['sem']
    year = request.GET['year']
    if year == '1':
        year = "FY"
    elif year == '2':
        year = "SY"
    else:
        year = "TY"
    div = request.GET['div']
    subjectCode = request.GET['subjectCode']

    # Class Check
    
    className = f"fa{dept}{sem}{div}"
    a,b = db.runQuery(f"SELECT * FROM {className.lower()}")
    print(b)
    res = ''
    status = False
    if a:
        c,d = db.runQuery(f"SELECT * FROM {className.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
        if len(d) > 0:
            request.session[f'{sec_key}_subjectInfo'] = f"{d[0][1]}-{d[0][0]}"
            request.session[f'{sec_key}_faculty'] = d[0][3]
            request.session[f'{sec_key}_sub_full_name'] = d[0][2]
            res = f"Subject : {d[0][2]}-({d[0][0]}) By {d[0][3]}"
            request.session[f'{sec_key}_SHORT_SUB'] = d[0][1]
            status = True
        else:
            stsus = False
            res = f"SAMS Service is not available for Subject-({subjectCode}). OR the Subject is Not Registered Yet!"
    else:
        stsus = False
        res = f"SAMS Service is not available for class {year}{className.upper()[2:]}"
    return JsonResponse({'result':res,
    "status":status
    })

def MARK_STUDENT_ATTENDANCE(request):
    global db
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT')
    if request.method == 'POST':
        request.session[f'{sec_key}_year'] = request.POST['year']
        request.session[f'{sec_key}_semester'] = request.POST['semester']
        request.session[f'{sec_key}_atttype'] = request.POST['atttype']
        request.session[f'{sec_key}_div'] = request.POST['division']
        request.session[f'{sec_key}_subjectcode'] = request.POST['subjectcode']
        request.session[f'{sec_key}_batch'] = request.POST['batch']

        semester = request.POST['semester']
        if semester == "1" or semester == "2":
            request.session[f'{sec_key}_year'] = "FY"
        elif semester == "3" or semester == "4":
            request.session[f'{sec_key}_year'] = "SY"
        elif semester == "5" or semester == "6":
            request.session[f'{sec_key}_year'] = "TY"


        SEM = request.session.get(f'{sec_key}_semester')
        ATT_TYPE = request.session.get(f'{sec_key}_atttype')
        DIV = request.session.get(f'{sec_key}_div')
        SUBJECT_CODE = request.session.get(f'{sec_key}_subjectcode')
        BATCH = request.session.get(f'{sec_key}_batch')
        DEPT = request.session.get(f'{sec_key}_dept')
        YEAR = request.session.get(f'{sec_key}_year')
        className = f"{YEAR}{DEPT}{DIV}"
        if ATT_TYPE == 'TH':
            a,b = db.runQuery(f"SELECT * FROM {className.lower()}")
            startRollNo = b[0][0]
            endRollNo = len(b)
            roll_numbers = list(range(startRollNo, endRollNo + 1))
        else:
            a,b = db.runQuery(f"SELECT * FROM {className.lower()} WHERE BATCH = '{BATCH}'")
            startRollNo = b[0][0]
            endRollNo = b[len(b)-1][0]
            roll_numbers = list(range(startRollNo, endRollNo + 1))
        
        ls = roll_numbers
        ls3 = []
        gap = []
        extraelem = len(ls)%3
        for i in ls:
            gap.append(i)
            if i % 3 == 0:
                newls = list(gap)
                ls3.append(newls)
                gap.clear()
        if extraelem > 0:
            newls = list(ls[len(ls)-1:])
            ls3.append(newls)

        if ATT_TYPE == "TH":
            sub = request.session.get(f'{sec_key}_subjectInfo')
            info = f"*Theory* Lecture Attenace of Subject {sub}."
            totalStd = len(roll_numbers)
        else:
            sub = request.session.get(f'{sec_key}_subjectInfo')
            info = f"*Practial* Attenace of Subject {sub} - (*Batch {BATCH}*)"
            totalStd = len(roll_numbers)

        parms = {
            "SEM" : SEM,
            "YEAR":YEAR,
            "ATT_TYPE" : ATT_TYPE,
            "DIV" : DIV,
            "SUBJECT_CODE" : SUBJECT_CODE,
            "BATCH" : BATCH,
            "DEPT" :DEPT,
            "className" : className,
            "endRollNo " : endRollNo,
            "startRollNo " : startRollNo,
            "roll_numbers" :ls3,
            "subjectInfo" : request.session.get(f'{sec_key}_subjectInfo'),
            "ATTENDACE_INFO" :info,
            "totalStd" : totalStd,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request,'MARK_ATTENDANCE/MARK_ATT.html',parms)

def MARKING_ATTENDACE(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')
    SEM = request.session.get(f'{sec_key}_semester')
    ATT_TYPE = request.session.get(f'{sec_key}_atttype')
    DIV = request.session.get(f'{sec_key}_div')
    SUBJECT_CODE = request.session.get(f'{sec_key}_subjectcode')
    BATCH = request.session.get(f'{sec_key}_batch')
    F_BATCH = BATCH
    DEPT = request.session.get(f'{sec_key}_dept')
    YEAR = request.session.get(f'{sec_key}_year')
    className = f"{YEAR}{DEPT}{DIV}"
    SHORT_SUB = request.session.get(f'{sec_key}_SHORT_SUB')
    if ATT_TYPE == 'TH':
        BATCH = f'{DIV}0'
    else:
        BATCH = f"{DIV}{BATCH}"

    rollNums = request.POST['absent']
    rolls = rollNums.split(',')
    now = datetime.now()

    # Format the date as dd-mm-yyyy
    formatted_date = now.strftime("%Y-%m-%d")
    formatted_date = str(formatted_date)

    if ATT_TYPE == 'TH':
        a,b = db.runQuery(f"SELECT * FROM {className.lower()}")
    else:
        a,b = db.runQuery(f"SELECT * FROM {className.lower()} WHERE BATCH='{F_BATCH}'")
    for data in b:
        if str(data[0]) in rolls:

            x,y = db.runQuery(f"INSERT INTO amscore (STUDENT_UID,FULL_NAME,CRT_DATE,AMS_TYPE,SUBJECT,BATCH,AMS_STATUS) values('{data[3]}','{data[1]}','{formatted_date}','{ATT_TYPE}','{SHORT_SUB}','{BATCH}','0')")
        else:
            x,y = db.runQuery(f"INSERT INTO amscore (STUDENT_UID,FULL_NAME,CRT_DATE,AMS_TYPE,SUBJECT,BATCH,AMS_STATUS) values('{data[3]}','{data[1]}','{formatted_date}','{ATT_TYPE}','{SHORT_SUB}','{BATCH}','1')")

    

    try:
        fac_name = request.session.get(f'{sec_key}_faculty')
        code = request.session.get(f'{sec_key}_subjectcode')
        sub_full_name = request.session.get(f'{sec_key}_sub_full_name')
        sub_data = f"{SHORT_SUB} ({sub_full_name}) - {code}"
        uname = request.session.get(f'{sec_key}_username')
        date_time = get_formatted_datetime()
        db.runQuery(f"INSERT INTO corelog VALUES('{uname}','{date_time}','{fac_name}','{SHORT_SUB}-{ATT_TYPE}', 'Marking Attendance of Class {className}','{sub_data}')")
    except Exception as e:
        print("Error",e)

    parms = {
            "SEM" : SEM,
            "YEAR":YEAR,
            "ATT_TYPE" : ATT_TYPE,
            "DIV" : DIV,
            "SUBJECT_CODE" : SUBJECT_CODE,
            "BATCH" : BATCH,
            "DEPT" :DEPT,
            "subjectInfo" : request.session.get(f'{sec_key}_subjectInfo'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
    return render(request,'MARK_ATTENDANCE/LOGOUT.html',parms)

def get_formatted_datetime():
    sec_key = request.COOKIES.get('acadx_sec_key')
    now = datetime.now()
    formatted_datetime = now.strftime("%Y-%m-%d %H:%M:%S")
    return formatted_datetime

def LOGOUT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT')
    return redirect('/MARK_ATTENDANCE/')

def LOG(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    date_data = request.POST.get('date')

    current_date = datetime.now().date()
    formatted_date = current_date.strftime('%Y-%m-%d')
    final_date = ""
    form_state = False
    if date_data is None:
        final_date = formatted_date
        form_state = False
    else:
        final_date = date_data
        form_state = True
    
    a,b = db.runQuery("SELECT USERNAME FROM prlhodfala")
    all_usernames = []
    for u in b:
        all_usernames.append(u[0])


    all_data = []
    for uname in all_usernames:
        fac_data = []
        a,b = db.runQuery(f"SELECT datetime,nameoffaculty,module FROM corelog WHERE username = '{uname}' AND datetime like '%{final_date}%'")
        if len(b) > 0:
            fac_name = uname + f" ({str(len(b))})"
            fac_data.append(fac_name)
            fac_data.append(b)
            all_data.append(fac_data)
    
    status = True
    if len(all_data) > 0:
        status = False
    else:
        status = True

    params = {
        'status' : status,
        'all_data': all_data,
        "date":final_date,
        'msg' : "No Recoreds Available for Selected Date!",
        "form_state":form_state,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, 'MARK_ATTENDANCE/LOG.html',params)