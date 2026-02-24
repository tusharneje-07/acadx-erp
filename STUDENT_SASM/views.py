from django.shortcuts import render,redirect
from django.conf import settings
import pymysql
import json
import os
import io
# Create your views here.

# Global Class For Database Operations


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
# Global Class For Database Operations

# Global Functions for Reading and Writing Json


def readJSON(filename, key):
    file_path = os.path.join(settings.BASE_DIR, 'Data', filename)
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            file_content = data[key]
            return file_content
    except FileNotFoundError:
        return "File Not Found"


def writeJSON(filename, key, newdata):
    filename = os.path.join(settings.BASE_DIR, 'Data', filename)
    with open(filename, 'r') as file:
        data = json.load(file)

    data[key] = newdata
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)
# Global Functions for Reading and Writing Json


def index(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_SDLOGIN'):
        return redirect('/LOGOUT')

    std_class = request.session.get(f'{sec_key}_SDCLASS')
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
    request.session[f'{sec_key}_semes'] = semes
    semester = readJSON('acadx.json', 'semester')
    parms = {
        'errors': False,
        'execution': False,
        'semester': semes,
        'e': "No Error Occurred!",
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            "version": os.getenv('VERSION', '2025.06.19'),
        
    }
    return render(request, 'STUDENT_SASM/STUDENT_SASM.html', parms)


def SELECT_STUDENT_SASM(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_SDLOGIN'):
        return redirect('/LOGOUT')
    db_name = readJSON('acadx.json', 'priority_database')
    dept = readJSON('config.json', 'dept')
    db = DatabaseOperations(db_name)

    enrollment = request.session.get(f'{sec_key}_SDUSER')
    std_class = request.session.get(f'{sec_key}_SDCLASS')
    scheme = request.POST.get('SCH')
    semester = request.POST.get('SEM')

    all_subject = []
    all_faculty = []
    all_abb = []
    all_full_name = []
    all_subject_code = []

    available_subject = []
    available_faculty = []
    available_full_name = []
    available_abb = []
    available_subject_code = []

    available_ut_subs = []
    available_ut_marks_subject = []
    try:
        fa_table_name = f"fa{dept}{semester}{std_class[-1]}"
        
        a, b = db.runQuery(
            f"SELECT SUBJECT_CODE,SUBJECT_NAME,SUBJECT_FULL_NAME,SUBJECT_FACULTY FROM {fa_table_name.lower()}")
        if a:
            for i in b:
                subject_code = i[0]
                subject_short_name = i[1]
                formatName = f"{std_class}{subject_short_name}{subject_code}{scheme}3"
                all_subject.append(formatName.lower())
                all_faculty.append(i[3])
                all_abb.append(i[1])
                all_full_name.append(i[2])
                all_subject_code.append(i[0])

        else:
            params = {
                'e': 'Internal Server Error - 100 Please Logout and Try Again!'
            }

        # Checking Available Subject Formats
        for sub in range(0, len(all_subject)):
            try:
                a, b = db.runQuery(f"SELECT * FROM {all_subject[sub].lower()}")
                if a:
                    available_subject.append(all_subject[sub].lower())
                    available_faculty.append(all_faculty[sub])
                    available_abb.append(all_abb[sub])
                    available_full_name.append(all_full_name[sub])
                    available_subject_code.append(all_subject_code[sub])

                    # for D5 and K5
                    forD5K5 = all_subject[sub][:-1] + '5'
                    a, b = db.runQuery(f"SELECT * FROM {forD5K5.lower()}")
                    if a:
                        available_ut_subs.append(forD5K5)
                        available_ut_marks_subject.append(
                            all_abb[sub] + f'-({all_subject_code[sub]})')
            except Exception as e:
                pass
        if len(available_subject) == 0:
            parms = {
                'errors': True,
                'execution': False,
                'semester': request.session.get(f'{sec_key}_semes'),
                'e': "No subjects have been registered yet. Please try again later. You will see the information once at least one subject is registered by the faculty.",
            }
            return render(request, 'STUDENT_SASM/STUDENT_SASM.html',parms)
        sendData_main = []

        # Getting Student Data
        try:
            for sub in available_subject:
                subjectData = []
                all_marks = []
                subject_faculty = ''
                total_pat = ''
                avg_total = []
                # Getting all Practical Makrs
                a, b = db.runQuery(
                    f"SELECT * FROM {sub.lower()} WHERE ENROLLMENT_NO = '{enrollment}'")
                if scheme == 'D':
                    all_marks = b[0][4:-2]
                    avg_total = b[0][-2:]
                else:
                    all_marks = b[0][4:-3]
                    avg_total = b[0][-3:-1]

                # Getting Total Practicals
                total_pat = str(len(all_marks))

                # Getting Subject Faculty
                subject_faculty = available_faculty[available_subject.index(
                    sub)]
                subject_code = available_subject_code[available_subject.index(
                    sub)]
                subject_name = available_full_name[available_subject.index(
                    sub)]
                subject_abb = available_abb[available_subject.index(sub)]
                # setting title to practical
                label = []
                for i in range(1, int(total_pat)+1):
                    label.append(f"Practical No. {i}")

                # Making Zip of Lables i.e Practical No. 1 and Marks i.e 25
                all_marks = zip(label, list(all_marks))

                subjectData.append(subject_code)
                subjectData.append(subject_name)
                subjectData.append(subject_abb)
                subjectData.append(subject_faculty)
                subjectData.append(total_pat)
                subjectData.append(all_marks)
                subjectData.append(list(avg_total)[0])
                subjectData.append(list(avg_total)[1])
                sendData_main.append(subjectData)
        except Exception as e:
            pass

        # Getting Data from D5/K5 Unit Test Marks
        ut_mark_data_send = []
        try:
            for sub, data in zip(available_ut_subs, available_ut_marks_subject):
                subject_ut = []
                if scheme == 'D':
                    a, b = db.runQuery(
                        f"SELECT UT1,UT2,UTAVG FROM {sub.lower()} WHERE ENROLLMENT_NO = {enrollment}")
                else:
                    a, b = db.runQuery(
                        f"SELECT UT1,UT2,AVG FROM {sub.lower()} WHERE ENROLLMENT_NO = {enrollment}")

                ut_marks = list(b[0])
                subject_ut.append(data)
                subject_ut.append(ut_marks)
                ut_mark_data_send.append(subject_ut)

        except Exception as e:
            pass

        studentDataSend = []
        a, b = db.runQuery(
            f"SELECT ROLL_NO, FULL_NAME, ENROLLMENT FROM {std_class.lower()} WHERE ENROLLMENT = '{enrollment}'")

        std_roll = b[0][0]
        std_name = b[0][1]
        std_enroll = b[0][2]
        std_subject = ', '.join(all_full_name)
        std_div = std_class.upper()[-1]
        std_class = std_class

        studentDataSend.append(std_roll)
        studentDataSend.append(std_name)
        studentDataSend.append(std_enroll)
        studentDataSend.append(std_class)
        studentDataSend.append(std_div)
        studentDataSend.append(std_subject)
        if scheme == 'K':
            UTMAX = readJSON('acadx.json','UT_MARK_K')
        else:
            UTMAX = readJSON('acadx.json','UT_MARK_I')
        


        params = {
            'student_data': studentDataSend,
            'utdata': ut_mark_data_send,
            'table_data': sendData_main,
            'errors': False,
            'execution': True,
            'semester': request.session.get(f'{sec_key}_semes'),
            'UTMAX':UTMAX,
            'e': "No Error Occurred!",
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            "version": os.getenv('VERSION', '2025.06.19'),
        }
        return render(request, 'STUDENT_SASM/STUDENT_SASM.html', params)

    except Exception as e:
        print(e)
        parms = {
            'errors': True,
            'execution': False,
            'semester': request.session.get(f'{sec_key}_semes'),
            'e': "Internal Server Error Occurred! Please Logout and Try Again!",
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            "version": os.getenv('VERSION', '2025.06.19'),
        }
        return render(request, 'STUDENT_SASM/STUDENT_SASM.html',parms)

    return render(request, 'STUDENT_SASM/STUDENT_SASM.html')
