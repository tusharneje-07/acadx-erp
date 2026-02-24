from django.shortcuts import render,redirect
import calendar
from datetime import datetime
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


# Create your views here.
def STUDENT_SAMS2(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    db = DatabaseOperations(readJSON("acadx.json",'priority_database'))
    if request.method == 'GET':
        if not request.session.get(f'{sec_key}_SDAUTH'):
            return redirect('/STUDENT_LOGIN')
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
        request.session[f'{sec_key}_SDYEAR'] = request.session.get(f'{sec_key}_SDCLASS')[0:2]
        request.session[f'{sec_key}_SDDEPT'] = request.session.get(f'{sec_key}_SDCLASS')[2:4]
        request.session[f'{sec_key}_SDDIV'] = request.session.get(f'{sec_key}_SDCLASS')[4]
        
        parms = {
            'student_enroll' : request.session.get(f'{sec_key}_SDUSER'),
            'SDYEAR' : request.session.get(f'{sec_key}_SDYEAR'),
            'SDDEPT' : request.session.get(f'{sec_key}_SDDEPT'),
            'SDDIV' : request.session.get(f'{sec_key}_SDDIV'),
            'SDNAME' : request.session.get(f'{sec_key}_SDNAME'),
            'semes' : semes,
            'form_submit' : False,
            'err' : False,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request,'STD_SAMS2.html',parms)
    else:
        try:            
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

            sem = request.POST.get('sem')
            month = request.POST.get('month')
            
            

            if not sem or not month:
                raise Exception('Invalid Input')
            
            # Getting General Information of Student
            faTableName = "FA"+request.session.get(f'{sec_key}_SDDEPT')+sem+request.session.get(f'{sec_key}_SDDIV')
            enroll = request.session.get(f'{sec_key}_SDUSER')

            # Fa Table Name
            a,b = db.runQuery(f"SELECT SUBJECT_NAME FROM {faTableName.lower()}")
            if not a or len(b) < 0:
                raise Exception("Data is Not Available for Selected Semester")
            subs = [sub[0] for sub in b]

            # Student Information
            a,b = db.runQuery(f"SELECT ROLL_NO,FULL_NAME,ENROLLMENT,BATCH FROM {std_class} WHERE ENROLLMENT LIKE '%{enroll}%'")
            if not a or len(b) < 0:
                raise Exception(f"Student Information is Not Available! Not Available for Class {std_class.upper()}.")
            std_roll = b[0][0]
            std_name = b[0][1]
            std_enroll = b[0][2]
            std_batch = b[0][3]
            std_month = calendar.month_name[int(month)]
            digit_month = (f'{list(calendar.month_name).index(std_month.capitalize()):02}')
            
            
            
            # Getting Data
            current_db_year = readJSON("acadx.json",'priority_database')
            years = current_db_year.split('_')[1]
            year1 = years[0:2]
            year2 = years[2:]
            if digit_month in ['01','02','03','04','05']:
                current_year = f"20{year2}"
            else:
                current_year = f"20{year1}"
                
            # If year is 2024-2025 Then,
            # JUN, JUL, AUG, SEP, OCT, NOV, DEC = 2024 
            # 06,07,08,09,10,11,12
            # JAN, FEB, MAR, APR, MAY = 2025
            # 01,02,03,04,05

            # Overll Data

            # Attended TH
            a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll.lower()}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")
            std_attended_TH = int(b[0][0])


            # Attended PR
            a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll.lower()}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_TYPE = 'PR' AND AMS_STATUS = '1'")
            std_attended_PR = int(b[0][0])


            # Taken TH
            a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll.lower()}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_TYPE = 'TH'")
            
            std_taken_TH = int(b[0][0])


            # Taken TH
            a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_TYPE = 'PR'")
            
            std_taken_PR = int(b[0][0])

            
            if std_taken_PR == 0 or std_taken_TH == 0:
                if std_taken_PR == 0 and std_taken_TH == 0:
                    th_per = "0.0"
                    pr_per = "0.0"
                elif std_taken_PR == 0: 
                    th_per = "{:.2f}".format((std_attended_TH/std_taken_TH)*100)
                    pr_per = "0.0"
                elif std_taken_TH == 0:
                    th_per = "0.0"
                    pr_per = "{:.2f}".format((std_attended_PR/std_taken_PR)*100)
            else:
                th_per = "{:.2f}".format((std_attended_TH/std_taken_TH)*100)
                pr_per = "{:.2f}".format((std_attended_PR/std_taken_PR)*100)
            

            th_pr_report = [std_taken_TH,std_attended_TH,th_per,std_taken_PR,std_attended_PR,pr_per]

            total_taken = std_taken_TH + std_taken_PR
            total_attended = std_attended_TH + std_attended_PR
            if total_taken == 0:
                overall_performance = 100.0
            else:
                overall_performance = float("{:.2f}".format((total_attended/total_taken)*100))

            if std_taken_PR == 0 or std_taken_TH == 0:
                if std_taken_PR == 0 and std_taken_TH == 0:
                    std_th_per = 0
                    std_pr_per = 0
                elif std_taken_PR == 0: 
                    std_th_per = int(((std_attended_TH/std_taken_TH)*100))
                    std_pr_per = 0
                elif std_taken_TH == 0:
                    std_th_per = 0
                    std_pr_per = int(((std_attended_PR/std_taken_PR)*100))
            else:
                std_th_per = int(((std_attended_TH/std_taken_TH)*100))
                std_pr_per = int(((std_attended_PR/std_taken_PR)*100))
            
            std_avg = int((std_th_per+std_pr_per)//2)

            th_pr_data = []
            th_pr_data.append(std_avg)
            th_pr_data.append(std_th_per)
            th_pr_data.append(std_pr_per)
            print(th_pr_data)

            subject_attendance = []
            print_subs = []
            for sub in subs:
                a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_STATUS = '1' AND SUBJECT = '{sub}' AND AMS_TYPE = 'TH'")
                std_attended_TH = int(b[0][0])

                a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND AMS_STATUS = '1' AND SUBJECT = '{sub}' AND AMS_TYPE = 'PR'")
                std_attended_PR = int(b[0][0])


                a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND SUBJECT = '{sub}' AND AMS_TYPE = 'TH'")
                std_taken_TH = int(b[0][0])


                a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{std_enroll}%' AND CRT_DATE LIKE '%{current_year}-{digit_month}%' AND SUBJECT = '{sub}' AND AMS_TYPE = 'PR'")
                std_taken_PR = int(b[0][0])

                std_taken = std_taken_TH + std_taken_PR
                std_attended = std_attended_TH + std_attended_PR
                if std_taken == 0:
                    sub_per = "100.00"
                else:
                    sub_per = "{:.2f}".format((std_attended/std_taken)*100)

                ls = [std_taken_TH,std_taken_PR,std_taken,std_attended_TH,std_attended_PR,std_attended]
                head = f"{sub} - {sub_per}%"
                sub_data = []
                sub_data.append(head)
                sub_data.append(sub)
                sub_data.append(ls)
                print_subs.append(sub_data)
                subject_attendance.append(sub_per)
            sendData = zip(subs,subject_attendance)
            parms = {
                'th_pr_report' : th_pr_report,
            'student_enroll' : request.session.get(f'{sec_key}_SDUSER'),
            'SDYEAR' : request.session.get(f'{sec_key}_SDYEAR'),
            'SDDEPT' : request.session.get(f'{sec_key}_SDDEPT'),
            'SDDIV' : request.session.get(f'{sec_key}_SDDIV'),
            'SDNAME' : request.session.get(f'{sec_key}_SDNAME'),
            'semes' : semes,
            'std_batch' : std_batch,
            'overall_performance' : overall_performance,
            'form_submit' : True,
            'err' : False,
            'sem' : sem,
            'month' : month,
            'std_roll':std_roll,
            'std_class':std_class.upper(),
            'std_name' : std_name,
            'std_enroll' :std_enroll,
            'std_month' : std_month,
            'sendData' : sendData,
            'th_pr_data' : th_pr_data,
            'print_subs' : print_subs,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request,'STD_SAMS2.html',parms)
        except Exception as e:
            parms = {
            'student_enroll' : request.session.get(f'{sec_key}_SDUSER'),
            'SDYEAR' : request.session.get(f'{sec_key}_SDYEAR'),
            'SDDEPT' : request.session.get(f'{sec_key}_SDDEPT'),
            'SDDIV' : request.session.get(f'{sec_key}_SDDIV'),
            'SDNAME' : request.session.get(f'{sec_key}_SDNAME'),
            'semes' : semes,
            'form_submit' : True,
            'err' : True,
            'error_data' : e,
            'sem' : sem,
            'month' : month,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request,'STD_SAMS2.html',parms)
