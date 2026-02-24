from django.shortcuts import render,redirect
import calendar
from datetime import *
import datetime
import json
import os
from django.conf import settings
import pymysql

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
        self.dbname = dbname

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
# Create your views here.
def index(request):
    if not request.session.get('SDAUTH'):
        return redirect('/STUDENT_LOGIN')
    std_class = request.session.get('SDCLASS')
    year = std_class[:2]
    semes = []
    if year == 'FY':
        semes.append('1')
        semes.append('2')
    if year == 'SY':
        semes.append('3')
        semes.append('4')
    if year == 'TY':
        semes.append('5')
        semes.append('6')
    request.session['semes'] = semes
    request.session['SDYEAR'] = request.session.get('SDCLASS')[0:2]
    request.session['SDDEPT'] = request.session.get('SDCLASS')[2:4]
    request.session['SDDIV'] = request.session.get('SDCLASS')[4]
    
    parms = {
        'formcontrol' : 'LEVEL1',
        'student_enroll' : request.session.get('SDUSER'),
        'SDYEAR' : request.session.get('SDYEAR'),
        'SDDEPT' : request.session.get('SDDEPT'),
        'SDDIV' : request.session.get('SDDIV'),
        'SDNAME' : request.session.get('SDNAME'),
        'semes' : semes,
    }
    if request.session.get('SDLOGIN'):
        return render(request,'STUDENT_SAMS/STUDENT_SAMS.html',parms)
    else:
        return render(request,'STUDENT_LOGIN/index.html',parms)

def MONTH_SELECT(request):
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    request.session['SDSEM'] = request.POST['sem']
    month = int(request.POST['month'])
    faTableName = "FA"+request.session.get('SDDEPT')+request.session.get('SDSEM')+request.session.get('SDDIV')
    a,b = db.runQuery(f"SELECT SUBJECT_NAME from {faTableName}")
    subject_list = []
    if not a:
        params = {
            'e' : f"Recored for Semester {request.POST['sem']} is Not Available!"
        }
        return render(request, 'STUDENT_DNOC/STUDENT_DNOC_ERROR.html',params)
    for i in b:
        subject_list.append(i[0])
    if int(month) == 0:
        month_name = "JAN-DEC"
    else:
        month_name = calendar.month_name[int(month)]
        current_year = date.today().year
        monthselected = str(datetime.date(current_year, month, 4))
        
    enroll = request.session.get('SDUSER')
    percentageList = []
    
    if int(month) == 0:
        for sub in subject_list:
            a,b = db.runQuery(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT LIKE '%{sub}%' AND STUDENT_UID LIKE '%{enroll}%'")
            totalTakenLecture = int(b[0][0])
            a,b = db.runQuery(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT LIKE '%{sub}%' AND STUDENT_UID LIKE '%{enroll}%' AND AMS_STATUS = '1'")
            totalAttendedLecture = int(b[0][0])

            if totalTakenLecture == 0:
                percentage = 0.0
            else:    
                percentage = float("{:.2f}".format((totalAttendedLecture/totalTakenLecture)*100))
            percentageList.append(percentage)
    else:
        monthselected = monthselected[:len(monthselected)-2]
        for sub in subject_list:
            a,b = db.runQuery(f"SELECT COUNT(*) FROM AMSCORE WHERE CRT_DATE like '{monthselected}%' AND SUBJECT LIKE '%{sub}%' AND STUDENT_UID LIKE '%{enroll}%'")
            totalTakenLecture = int(b[0][0])
            a,b = db.runQuery(f"SELECT COUNT(*) FROM AMSCORE WHERE CRT_DATE like '{monthselected}%' AND SUBJECT LIKE '%{sub}%' AND STUDENT_UID LIKE '%{enroll}%' AND AMS_STATUS = '1'")
            totalAttendedLecture = int(b[0][0])

            if totalTakenLecture == 0:
                percentage = 0.0
            else:    
                percentage = float("{:.2f}".format((totalAttendedLecture/totalTakenLecture)*100))
            percentageList.append(percentage)

    sum = 0
    overallPer = 100.00 
    for i in percentageList:
        sum += i
    overallPer = "{:.2f}".format((sum/(len(subject_list)*100))*100)
    

    sentTableData = zip(subject_list, percentageList)
    parms = {
        'formcontrol' : True,
        'student_enroll' : request.session.get('SDUSER'),
        'SDYEAR' : request.session.get('SDYEAR'),
        'SDDEPT' : request.session.get('SDDEPT'),
        'SDSEM' : request.session.get('SDSEM'),
        'SDDIV' : request.session.get('SDDIV'),
        'SDNAME' : request.session.get('SDNAME'),
        'MONTH' : month_name,
        'overallPer' :overallPer,
        'sentTableData' : sentTableData,
        'semes' : request.session.get('semes'),
    }
    return render(request,'STUDENT_SAMS/STUDENT_SAMS.html',parms)

