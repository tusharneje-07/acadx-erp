from django.shortcuts import render
import os
import json
from django.conf import settings
import pymysql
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
    sec_key = request.COOKIES.get('acadx_sec_key')
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    request.session[f'{sec_key}_SDYEAR'] = request.session.get(f'{sec_key}_SDCLASS')[0:2]
    request.session[f'{sec_key}_SDDEPT'] = request.session.get(f'{sec_key}_SDCLASS')[2:4]
    request.session[f'{sec_key}_SDDIV'] = request.session.get(f'{sec_key}_SDCLASS')[4]
    parms = {
        'formcontrol' : 'LEVEL1',
        'student_enroll' : request.session.get(f'{sec_key}_SDUSER'),
        'SDYEAR' : request.session.get(f'{sec_key}_SDYEAR'),
        'SDDEPT' : request.session.get(f'{sec_key}_SDDEPT'), 
        'SDDIV' : request.session.get(f'{sec_key}_SDDIV'),
        'SDNAME' : request.session.get(f'{sec_key}_SDNAME'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/')
    }
    if request.session.get(f'{sec_key}_SDLOGIN'):
        return render(request, 'STUDENT_DNOC/STUDENT_DNOC.html',parms)
    else:
        return render(request,'STUDENT_LOGIN/index.html',parms)

def SELECT_SEM(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    db = DatabaseOperations(readJSON('acadx.json','priority_database'))
    print(db.getDBInfo())
    SDYEAR = request.session.get(f'{sec_key}_SDCLASS')[0:2]
    SDDEPT = request.session.get(f'{sec_key}_SDCLASS')[2:4]
    print(SDDEPT)
    SDDIV = request.session.get(f'{sec_key}_SDCLASS')[4]
    enroll = str(request.session.get(f'{sec_key}_SDUSER'))
    sem = request.GET['SEM']
    

    try:
        if not request.GET['SEM']:
            sem = request.GET['SEM']
            raise Exception(f"Clearance form for Semester {sem} is not available. Please choose your current semester, or note that the clearance form has not been created yet by the Head of Department.")
        dncoTableName = SDYEAR + SDDEPT + str(sem) + SDDIV + 'noc'

        a,b = db.runQuery(f"SELECT * FROM {dncoTableName.lower()} WHERE ENROLLMENT_NO = '{enroll}'")

        if not a:
            raise Exception(f"Clearance form for Semester {sem} is not available. Please choose your current semester, or note that the clearance form has not been created yet by the Head of Department.")
        masterStatus = b[0]
        masterStatus = masterStatus[len(masterStatus)-1]



        fatablename = "fa"+f"{SDDEPT}{str(sem)}{SDDIV}"
        check, subjects = db.runQuery(f"SELECT SUBJECT_CODE,SUBJECT_NAME FROM {fatablename.lower()}")

        sendDataOfStudentNOCBySubject = []
        for sub in subjects:
            subIndividual = []
            subjectTableName = SDYEAR + SDDEPT + SDDIV + sub[1] + sub[0] + "dnoc"

            a,b = db.runQuery(f"SELECT LAB_MANUAL,MICRO_PROJECT FROM {subjectTableName.lower()} WHERE ENROLLMENT_NO = {enroll}")

            if not a:
                raise Exception(f"The clearance form for all subjects in Semester {sem} for your class has not been registered yet. You will be able to see it once it is created")
            status = list(b[0])


            subIndividual.append(f"{sub[1]} ({sub[0]})")
            for a in status:
                subIndividual.append(a)
            sendDataOfStudentNOCBySubject.append(subIndividual)
            
        print(sendDataOfStudentNOCBySubject)
        parms = {   
            'formcontrol' : '',
            'student_enroll' : request.session.get(f'{sec_key}_SDUSER'),
            'SDYEAR' : request.session.get(f'{sec_key}_SDYEAR'),
            'SDDEPT' : request.session.get(f'{sec_key}_SDDEPT'),
            'SDDIV' : request.session.get(f'{sec_key}_SDDIV'),
            'SDNAME' : request.session.get(f'{sec_key}_SDNAME'),
            'sendDataOfStudentNOCBySubject' : sendDataOfStudentNOCBySubject,
            'masterStatus' : masterStatus,
            'classsem' : f"{SDYEAR}{SDDEPT}, DIV - {SDDIV}, & SEM - {sem}",
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/')
            
        }
        return render(request, 'STUDENT_DNOC/STUDENT_DNOC.html',parms)
    except Exception as e:
        parms = {
            'e' : e,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/')
        }
        return render(request, 'STUDENT_DNOC/STUDENT_DNOC_ERROR.html',parms)