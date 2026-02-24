from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
import os
import math
import io
import datetime
import math
import requests
from django.conf import settings
import json
import pymysql
import google.generativeai as genai


# Global Class and File Intraction Functions ------------- START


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


def writeJSON(filename, key, newdata):
    filename = os.path.join(settings.BASE_DIR, 'Data', filename)
    with open(filename, 'r') as file:
        data = json.load(file)

    data[key] = newdata
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)


def getNotification(url):
    try:
        url = os.getenv('NOTIFICATION_URL', url)
        response = requests.get(url)
        response.raise_for_status()
        data = json.loads(response.text)
        all_alerts = data["in-app-alerts"]
        return all_alerts
    except Exception as e:
        print(e)
        old_rec = readJSON("error_log.json", "SAMS2_ERROR")
        current_datetime = datetime.datetime.now()
        new_err = f"##ERROR | EP: getNotification() | EPDE : {str(e)} | DT: {current_datetime}"
        old_rec.append(new_err)
        writeJSON("error_log.json", "SAMS2_ERROR", old_rec)
        notifications = ["Error While Loading Notifications!"]
        return notifications
# Global Class and File Intraction Functions ------------- END


# Gemini Configuration --------------------------------

# Configure the API key
genai.configure(api_key=readJSON("ai.config.json", "API_KEY"))

# Initialize the model
model = genai.GenerativeModel(
    model_name=readJSON("ai.config.json", "model_name"),
    generation_config=readJSON("ai.config.json", "generation_config"),
)


# Gemini Configuration --------------------------------


# SAMS Oriented Classes And Functions -------------------------------- START
def get_class_attendace(db_name, abb, class_name, date):
    db = DatabaseOperations(db_name)
    class_name = class_name.upper()
    try:
        if abb:
            a, b = db.runQuery(f"SELECT COUNT(*) FROM {class_name.lower()}")
            if a:
                a, total = db.runQuery(f"SELECT COUNT(*) FROM {class_name.lower()}")

                a, absent = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{class_name.lower()}%' AND CRT_DATE = '{date}' AND AMS_STATUS = '0'")

                a, todays = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{class_name.lower()}%' AND CRT_DATE = '{date}'")

                divide_by = max(1, int(todays[0][0]) // int(total[0][0]))
                ab = math.ceil(int(absent[0][0]) / divide_by)
                pr = int(total[0][0]) - ab

                return ab, pr

            else:
                return 0, 100
        else:
            a, total = db.runQuery(f"SELECT COUNT(*) FROM {class_name.lower()}")
            a, absent = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{class_name.lower()}%' AND CRT_DATE = '{date}' AND AMS_STATUS = '0'")
            a, todays = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{class_name.lower()}%' AND CRT_DATE = '{date}'")
            divide_by = max(1, int(todays[0][0]) // int(total[0][0]))
            ab = math.ceil(int(absent[0][0]) / divide_by)
            class_per = 100.00 - float("{:.2f}".format((ab/(total[0][0]))*100))
            return class_per, total
    except Exception as e:
        old_rec = readJSON("error_log.json", "SAMS2_ERROR")
        current_datetime = datetime.datetime.now()
        new_err = f"##ERROR | EP: get_class_attendace() | EPDE : {str(e)} | DT: {current_datetime}"
        old_rec.append(new_err)
        writeJSON("error_log.json", "SAMS2_ERROR", old_rec)
        return 0,0

# SAMS Oriented Classes And Functions -------------------------------- END


# Create your views here.
def DASHBOARD(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')
    try:
        if request.session.get(f'{sec_key}_authstatus'):
            today = datetime.datetime.today()
            today_date = today.strftime("%Y-%m-%d")
            database_selected = request.session.get(f'{sec_key}_database')
            db = DatabaseOperations(database_selected)
            dashboard_selected_class = readJSON(
                "sams.config.json", "dashboard_selected_class")
            username = request.session.get(f'{sec_key}_username')
            usertype = request.session.get(f'{sec_key}_usertype')

            dashboard_selected_class = readJSON(
                "sams.config.json", "dashboard_selected_class")
            dashboard_selected_class_full = readJSON(
                "sams.config.json", "dashboard_selected_class_full")

            # Student Attendance Dashboard
            dashboard_per = []
            for class_name in dashboard_selected_class:
                per, total = get_class_attendace(
                    database_selected, False, f"{class_name}", today_date)
                dashboard_per.append(per)

            # Overall Percentage
            overall_per = "{:.2f}".format(
                sum(dashboard_per) / len(dashboard_per))

            
            ab_report = [list(get_class_attendace(database_selected, True, class_name, today_date))
                         for class_name in dashboard_selected_class]
            notifications = getNotification(
                "https://acadx.tusharneje.online/notification.php")

            params = {
                'username': username,
                'type': usertype,
                'dashboard_per': dashboard_per,
                'overall_per': overall_per,
                'ab_report': ab_report,
                'notifications': notifications,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
        return render(request, "SAMS2_DASHBOARD.html", params)
    except Exception as e:
        old_rec = readJSON("error_log.json", "SAMS2_ERROR")
        current_datetime = datetime.datetime.now()
        new_err = f"##ERROR | EP: DASHBOARD | EPDE : {str(e)} | DT: {current_datetime} | SPER : Unable to Load Dashboard Due to Error Directly Redirecting to to the DAY_ATTENDANCE"
        old_rec.append(new_err)
        writeJSON("error_log.json", "SAMS2_ERROR", old_rec)
        return redirect("/SAMS2/DAY_ATTENDANCE/")


def WEEKLY_REPORT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/')
    dashboard_selected_class = readJSON(
        "sams.config.json", "dashboard_selected_class")
    database_selected = request.session.get(f'{sec_key}_database')
    try:
        raw_body = request.body.decode('utf-8')
        data = json.loads(raw_body)
        dates = data['data']

        weekly = []
        for date in dates:
            date = "2024-"+date
            dashboard_per = []
            dashboard_per = [
                get_class_attendace(database_selected,
                                    False, class_name, date)[0]
                for class_name in dashboard_selected_class
            ]
            overll = sum(dashboard_per)//len(dashboard_per)
            weekly.append(overll)
        return JsonResponse({"data": weekly})

    except Exception as e:
        arr = [100.0,100.0,100.0,100.0,100.0,100.0,100.0]
        old_rec = readJSON("error_log.json", "SAMS2_ERROR")
        current_datetime = datetime.datetime.now()
        new_err = f"##ERROR | EP: WEEKLY_REPORT | EPDE : {str(e)} | DT: {current_datetime}"
        old_rec.append(new_err)
        writeJSON("error_log.json", "SAMS2_ERROR", old_rec)
        return JsonResponse({"data": arr})


def DAY_ATTENDANCE(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')
    username = request.session.get(f'{sec_key}_username')
    usertype = request.session.get(f'{sec_key}_usertype')
    notifications = getNotification(
        "https://acadx.tusharneje.online/notification.php")
    params = {
        'username': username,
        'type': usertype,
        'notifications': notifications,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }

    return render(request, "SAMS2_DAY_ATT.html", params)


def DAY_ATTENDANCE_FETCH(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    username = request.session.get(f'{sec_key}_username')
    usertype = request.session.get(f'{sec_key}_usertype')
    database_selected = request.session.get(f'{sec_key}_database')
    db = DatabaseOperations(database_selected)
    notifications = getNotification(
        "https://acadx.tusharneje.online/notification.php")

    if request.method == 'POST':
        date = request.POST.get('date')
        year = request.POST.get('year')
        div = request.POST.get('div')
        student = 'student' in request.POST
        parent = 'parent' in request.POST
        dept = readJSON('config.json', 'dept')
        class_name = f'{year}{dept}{div}'.upper()

        query = f"SELECT STUDENT_UID FROM amscore WHERE STUDENT_UID LIKE '%{class_name.lower()}%' AND CRT_DATE LIKE '%{date}%' AND AMS_STATUS = '0'"
        a, b = db.runQuery(query)
        enrollments = set()
        if len(b) > 0:
            for i in b:
                enroll = i[0][4:-5]
                enrollments.add(enroll)

        final_data = []
        for enroll in sorted(enrollments):
            if student and parent:
                query = f"SELECT ROLL_NO, ENROLLMENT, FULL_NAME, STUDENT_CONTACT, PARENT_CONTACT FROM {class_name.lower()} WHERE ENROLLMENT = '{enroll}'"
            elif student:
                query = f"SELECT ROLL_NO, ENROLLMENT, FULL_NAME, STUDENT_CONTACT FROM {class_name.lower()} WHERE ENROLLMENT = '{enroll}'"
            elif parent:
                query = f"SELECT ROLL_NO, ENROLLMENT, FULL_NAME, PARENT_CONTACT FROM {class_name.lower()} WHERE ENROLLMENT = '{enroll}'"
            else:
                query = f"SELECT ROLL_NO, ENROLLMENT, FULL_NAME FROM {class_name.lower()} WHERE ENROLLMENT = '{enroll}'"

            a, b = db.runQuery(query)
            final_data.append(b[0])

        copy_data = ""
        if len(final_data) > 0:
            hasrows = True
            for r in final_data:
                row_data = ' '.join(map(str, r))
                copy_data += row_data + ' | '
        else:
            hasrows = False

        params = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'form_update': True,
            'date': date,
            'year': year,
            'total_std': len(final_data),
            'copy_data': copy_data,
            'div': div,
            'student': student,
            'parent': parent,
            'final_data': final_data,
            'class_name': class_name,
            'hasrows': hasrows,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, "SAMS2_DAY_ATT.html", params)
    else:
        params = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, "SAMS2_DAY_ATT.html", params)


def SEND_WHATSAPP_MSG(request):
    return JsonResponse({})


def ATTENDANCE_SHEET(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')

    if request.method == 'GET':
        username = request.session.get(f'{sec_key}_username')
        usertype = request.session.get(f'{sec_key}_usertype')
        notifications = getNotification(
            "https://acadx.tusharneje.online/notification.php")
        params = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'form_submit': False,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }

        return render(request, "SAMS2_ATT_SHEET.html", params)

    else:
        username = request.session.get(f'{sec_key}_username')
        usertype = request.session.get(f'{sec_key}_usertype')
        database_selected = request.session.get(f'{sec_key}_database')
        db = DatabaseOperations(database_selected)
        notifications = getNotification(
            "https://acadx.tusharneje.online/notification.php")

        try:
            year = request.POST.get('year')
            sem = request.POST.get('semester')
            div = request.POST.get('division')
            to_date = request.POST.get('to_date')
            from_date = request.POST.get('from_date')
            avg_of = 'avg_of' in request.POST
            count_display = 'count_display' in request.POST
            max_attendance = 'max_attendance' in request.POST
            batch_sep = 'batch_sep' in request.POST
            dept = readJSON('config.json', 'dept')

            # Get Subject Name and Codes
            fa_table_name = f"fa{dept}{sem}{div}"
            class_name = f"{year}{dept}{div}"
            a, b = db.runQuery(
                f"SELECT SUBJECT_CODE,SUBJECT_NAME FROM {fa_table_name.lower()}")
            if not a or len(b) < 0:
                raise Exception(
                    f"Faculty Table ({fa_table_name.upper()}) not found! ")
            subject_codes = [i[0] for i in b]
            subject_names = [i[1] for i in b]
            subject_name_code = [f"{n} - {c}" for c,
                                 n in zip(subject_codes, subject_names)]

            # Class Info
            a, b = db.runQuery(f"SELECT COUNT(*) FROM {class_name.lower()}")
            if not a or len(b) < 0:
                raise Exception(f"Class {class_name.upper()} not found!")
            class_count = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '1'")
            b1_cnt = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '2'")
            b2_cnt = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '3'")
            b3_cnt = int(b[0][0])

            # Calculating the Total Taken Theory and Practical
            count_lect_pact_DISP = []
            count_lect_pact = []
            total_taken_subs = []
            batch_taken_data = []
            for sub_name in subject_names:
                a, b = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH' AND STUDENT_UID LIKE '%{class_name}%'")
                total_taken_TH = int(int(b[0][0]) // class_count)

                # Batch 1
                a, b1 = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND BATCH = '{str(div).upper()}1'")

                # Batch 2
                a, b2 = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND BATCH = '{str(div).upper()}2'")

                # Batch 3
                a, b3 = db.runQuery(
                    f"SELECT COUNT(*) FROM amscore WHERE SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND BATCH = '{str(div).upper()}3'")

                b1 = int(b1[0][0]//b1_cnt)
                b2 = int(b2[0][0]//b2_cnt)
                b3 = int(b3[0][0]//b3_cnt)

                if avg_of:
                    total_taken_PR = int((b1+b2+b3)//3)
                else:
                    total_taken_PR = int(max([b1, b2, b3]))

                total_taken = int(total_taken_TH) + int(total_taken_PR)

                sub_per = "*/100%"

                if count_display:
                    total_taken_PR_DISP = f"{total_taken_PR}<br>({b1}, {b2}, {b3})"
                    total_taken_DISP = f"&plusmn; {total_taken}"
                else:
                    total_taken_PR_DISP = f"{total_taken_PR}"
                    total_taken_DISP = f"{total_taken}"

                count_lect_pact_DISP.append(total_taken_TH)
                count_lect_pact_DISP.append(total_taken_PR_DISP)
                count_lect_pact_DISP.append(total_taken_DISP)
                count_lect_pact_DISP.append(sub_per)

                count_lect_pact.append(total_taken_TH)
                count_lect_pact.append(total_taken_PR)
                count_lect_pact.append(total_taken)
                count_lect_pact.append(sub_per)

                if max_attendance:
                    ls = []
                    ls.append(total_taken_TH)
                    ls.append(total_taken_PR)
                    total_taken_subs.append(ls)
                else:
                    total_taken_subs.append(total_taken)

                if batch_sep:
                    ls = []
                    ls.append(b1)
                    ls.append(b2)
                    ls.append(b3)
                    batch_taken_data.append(ls)

            a, class_data = db.runQuery(f"SELECT * FROM {class_name.lower()}")

            std_data = []
            overall_performance = 0.0
            for student in class_data:
                student_roll = student[0]
                student_name = student[1]
                subject_wise_block = []

                subject_wise_block.append(student_roll)
                subject_wise_block.append(student_name)

                total_per = 0
                for sub_name in subject_names:
                    # Theory of student
                    student_enrollment = student[2]
                    student_batch = student[4]
                    a, student_attended_TH = db.runQuery(
                        f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{student_enrollment}%' AND SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")

                    a, student_attended_PR = db.runQuery(
                        f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{student_enrollment}%' AND SUBJECT = '{sub_name}' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND AMS_STATUS = '1'")

                    student_attended_TH = int(student_attended_TH[0][0])
                    student_attended_PR = int(student_attended_PR[0][0])
                    student_attended_TOT = student_attended_TH+student_attended_PR

                    subject_total_taken = total_taken_subs[subject_names.index(
                        sub_name)]

                    if max_attendance:
                        # Theory...
                        if subject_total_taken[0] == 0:
                            TH_PER = float("00.00")
                        else:
                            TH_PER = float("{:.2f}".format(
                                (student_attended_TH/subject_total_taken[0])*100))

                        # Practical...
                        if batch_sep:
                            taken_pr = batch_taken_data[subject_names.index(
                                sub_name)]
                            taken_pr = taken_pr[int(student_batch)-1]
                            if taken_pr == 0:
                                PR_PER = float("00.00")
                            else:
                                PR_PER = float("{:.2f}".format(
                                    (student_attended_PR/taken_pr)*100))
                        else:
                            if subject_total_taken[1] == 0:
                                PR_PER = float("00.00")
                            else:
                                PR_PER = float("{:.2f}".format(
                                    (student_attended_PR/subject_total_taken[1])*100))

                        STD_PER = "{:.2f}".format(float((TH_PER + PR_PER) / 2))

                    else:
                        if subject_total_taken == 0:
                            STD_PER = float("00.00")
                        else:
                            STD_PER = float("{:.2f}".format(
                                (student_attended_TOT/subject_total_taken)*100))

                    subject_wise_block.append(student_attended_TH)
                    subject_wise_block.append(student_attended_PR)
                    subject_wise_block.append(student_attended_TOT)
                    subject_wise_block.append(f"{STD_PER}%")
                    total_per += float(STD_PER)

                subject_wise_block.append("{:.2f}%".format(total_per))
                subject_wise_block.append("{:.2f}%".format(
                    total_per/len(subject_name_code)))
                overall_performance += float(
                    "{:.2f}".format(total_per/len(subject_name_code)))
                std_data.append(subject_wise_block)

            overall_performance = "{:.2f}".format(
                overall_performance/class_count)
            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'form_submit': True,
                'err': False,
                'year': year,
                'sem': sem,
                'div': div,
                'to_date': to_date,
                'from_date': from_date,
                'class_name': class_name,
                'count_lect_pact_DISP': count_lect_pact_DISP,
                'subject_name_code': subject_name_code,
                'total_per': len(subject_name_code)*100,
                'std_data': std_data,
                'batch_sep': batch_sep,
                'max_attendance': max_attendance,
                'count_display': count_display,
                'avg_of': avg_of,
                'overall_performance': overall_performance,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }

            return render(request, "SAMS2_ATT_SHEET.html", params)
        except Exception as e:
            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'form_submit': True,
                'err': True,
                'year': year,
                'sem': sem,
                'div': div,
                'to_date': to_date,
                'from_date': from_date,
                'batch_sep': batch_sep,
                'max_attendance': max_attendance,
                'count_display': count_display,
                'avg_of': avg_of,
                'error_data': e,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, "SAMS2_ATT_SHEET.html", params)


def LOW_ATTENDANCE(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')
    if request.method == 'GET':
        username = request.session.get(f'{sec_key}_username')
        usertype = request.session.get(f'{sec_key}_usertype')
        limit = readJSON('acadx.json', 'LOW_ATT_PER')
        notifications = getNotification(
            "https://acadx.tusharneje.online/notification.php")
        params = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'form_submit': False,
            'limit': limit,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }

        return render(request, "SAMS2_LOW_ATT.html", params)
    else:
        try:
            username = request.session.get(f'{sec_key}_username')
            usertype = request.session.get(f'{sec_key}_usertype')
            limit = readJSON('acadx.json', 'LOW_ATT_PER')
            low_attendance_classes = readJSON(
                'sams.config.json', 'low_attendance_classes')
            notifications = getNotification(
                "https://acadx.tusharneje.online/notification.php")
            database_selected = request.session.get(f'{sec_key}_database')
            db = DatabaseOperations(database_selected)

            from_date = request.POST.get('from_date')
            to_date = request.POST.get('to_date')

            att_limit = request.POST.get('low_limit')
            integer = 'integer' in request.POST
            round_down = False
            if not integer:
                round_down = 'round_down' in request.POST
            only_th = 'only_th' in request.POST

            send_data = []
            for class_name in low_attendance_classes:
                a, b = db.runQuery(f"SELECT * FROM {class_name.lower()}")
                if not a or len(b) == 0:
                    raise Exception(f"Class '{class_name}' is not found!")
                class_count = len(b)
                class_data = []
                class_data.append(class_name)
                student_data = []
                for std_data in b:
                    roll_no = std_data[0]
                    name = std_data[1]
                    enroll = std_data[2]
                    batch = std_data[4]
                    a, b = db.runQuery(
                        f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '{batch}'")
                    batch_count = int(b[0][0])
                    total_taken = 0
                    total_attended = 0
                    if only_th:
                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH'")
                        total_taken = int(b[0][0])//class_count
                        if total_taken <= 0:
                            raise Exception(
                                f"No Records are avilable from {from_date} to {to_date}!")

                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enroll}%' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")
                        total_attended = int(b[0][0])
                    else:
                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH'")
                        total_TH = int(b[0][0])//class_count

                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enroll}%' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")
                        total_attended_TH = int(b[0][0])

                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{class_name}%' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND BATCH LIKE '%{batch}%'")

                        total_PR = int(b[0][0])//batch_count

                        a, b = db.runQuery(
                            f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enroll}%' AND CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND AMS_STATUS = '1'")
                        total_attended_PR = int(b[0][0])

                        total_taken = total_TH+total_PR
                        total_attended = total_attended_TH+total_attended_PR
                        if total_taken <= 0:
                            raise Exception(
                                f"No Records are avilable from {from_date} to {to_date}!")

                    student_att_per = float("{:.2f}".format(
                        (total_attended/total_taken)*100))
                    if integer:
                        att_per = math.ceil(student_att_per)
                    else:
                        if round_down:
                            att_per = math.floor(student_att_per)
                        else:
                            att_per = student_att_per

                    att_limit = float("{:.2f}".format(float(limit)))

                    if att_limit > att_per:
                        ls = []
                        ls.append(roll_no)
                        ls.append(name)
                        ls.append(enroll)
                        ls.append(f"{att_per}%")
                        student_data.append(ls)

                class_data.append(student_data)
                send_data.append(class_data)

            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'form_submit': True,
                'err': False,
                'to_date': to_date,
                'from_date': from_date,
                'limit': att_limit,
                'send_data': send_data,
                'only_th': only_th,
                'round_down': round_down,
                'integer': integer,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, "SAMS2_LOW_ATT.html", params)
        except Exception as e:
            username = request.session.get(f'{sec_key}_username')
            usertype = request.session.get(f'{sec_key}_usertype')
            limit = readJSON('acadx.json', 'LOW_ATT_PER')
            notifications = getNotification(
                "https://acadx.tusharneje.online/notification.php")
            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'form_submit': True,
                'err': True,
                'error_data': e,
                'only_th': only_th,
                'round_down': round_down,
                'integer': integer,
                'to_date': to_date,
                'from_date': from_date,
                'limit': att_limit,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, "SAMS2_LOW_ATT.html", params)


def GENERATE(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    onlyOneResponse = "1. Give Only One Option Do not Generate more than one Options."
    useProfessionalLang = "2. Use Professional Language For Generating Content."
    useSimpleEnglish = "3. Use Simple English for Generating Content."
    doNotFormat = "4. Do not use Formatting for Generating Content. ex. Do Not Use ** for bold text like that."
    onlyAnswer = "5. Give Only Answers of the Question do not add text above the content like Here is your answer and phrases like this."
    useEmojies = "6. Use Possible Emojies While Generating Content."
    IMP_NOTE = doNotFormat

    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/LOGOUT/')
    max_words = readJSON("ai.config.json", "max_words")
    generation_limit_max = readJSON("ai.config.json", "generation_limit_max")
    generation_limit = readJSON("ai.config.json", "generation_limit")

    if request.method == "GET":
        username = request.session.get(f'{sec_key}_username')
        usertype = request.session.get(f'{sec_key}_usertype')
        notifications = getNotification(
            "https://acadx.tusharneje.online/notification.php")
        parms = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'max_words': max_words,
            'generation_limit_max': generation_limit_max,
            'generation_limit': generation_limit,
            'token_limit' : generation_limit_max - generation_limit,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, 'SAMS2_GENERATIVE_REPORT.html', parms)
    else:
        generation_limit = readJSON("ai.config.json", "generation_limit")
        try:
            raw_body = request.body.decode('utf-8')
            data = json.loads(raw_body)
            content = str(data['content'])
            if generation_limit >= generation_limit_max:
                raise Exception("TOKEN_ERROR")

            limit = generation_limit + 1
            writeJSON("ai.config.json", "generation_limit", limit)

            if content == '' or content == None or len(content) <= 0:
                response = generate_responses("Hello...")
                ret_data = {
                    'response': str(response) + " (Please Enter Content to Continue)",
                    'output': True,
                    'err': False,
                    'generation_limit_max': generation_limit_max,
                    'token_limit' : generation_limit_max - limit
                }
                return JsonResponse(ret_data)
            else:
                if len(content) <= 10:
                    content = f"{content}"
                else:
                    content = f"{content} and Follow the Following Rules {IMP_NOTE}"

                response = generate_responses(content)
                ret_data = {
                    'response': str(response),
                    'output': True,
                    'err': False,
                    'generation_limit_max': generation_limit_max,
                    'token_limit' : generation_limit_max - limit
                }
                return JsonResponse(ret_data)
        except Exception as e:
            if str(e) == "TOKEN_ERROR":
                ret_data = {
                    'response': "",
                    'output': False,
                    'err': True,
                    'error_data': "Usage limit hit! Unlock more features by upgrading."
                }
            else:

                ret_data = {
                    'response': "Oops! This didn’t work out. Maybe give something else a go?",
                    'output': False,
                    'err': True,
                    'error_data': "Please provide more detail or a different query."
                }
            return JsonResponse(ret_data)

    username = request.session.get(f'{sec_key}_username')
    usertype = request.session.get(f'{sec_key}_usertype')
    notifications = getNotification(
        "https://acadx.tusharneje.online/notification.php")
    parms = {
        'username': username,
        'type': usertype,
        'notifications': notifications,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, 'SAMS2_GENERATIVE_REPORT.html', parms)


def generate_responses(user_input):
    chat_session = model.start_chat(
        history=[]
    )

    response = chat_session.send_message(user_input)

    return response.text


def SUBJECT_ATTENDANCE(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    database_selected = request.session.get(f'{sec_key}_database')
    db = DatabaseOperations(database_selected)
    if request.method == 'GET':
        if not request.session.get(f'{sec_key}_authstatus'):
            return redirect('/LOGOUT/')
        username = request.session.get(f'{sec_key}_username')
        usertype = request.session.get(f'{sec_key}_usertype')
        notifications = getNotification(
            "https://acadx.tusharneje.online/notification.php")

        a, b = db.runQuery("SELECT SUBJECT_NAME FROM centralsubject")
        subs = [i[0] for i in b]

        params = {
            'username': username,
            'type': usertype,
            'notifications': notifications,
            'subs': subs,
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        }
        return render(request, 'SAMS2_SUB_ATT.html', params)
    else:
        a, b = db.runQuery("SELECT SUBJECT_NAME FROM centralsubject")
        subs = [i[0] for i in b]
        year = request.POST['year']
        sem = request.POST['sem']
        div = request.POST['div']
        subject = str(request.POST['subject']).upper()
        from_date = request.POST['from']
        to_date = request.POST['to']
        dept = readJSON('config.json', 'dept')
        if not request.session.get(f'{sec_key}_authstatus'):
            return redirect('/LOGOUT/')
        try:
            username = request.session.get(f'{sec_key}_username')
            usertype = request.session.get(f'{sec_key}_usertype')
            notifications = getNotification(
                "https://acadx.tusharneje.online/notification.php")

            # Calculation Starts
            fatablename = str("fa"+dept+sem+div).upper()
            class_name = str(year+dept+div).upper()
            a, b = db.runQuery(f"SELECT SUBJECT_NAME FROM {fatablename.lower()}")
            if not a:
                raise Exception(
                    f"Subjects for Class {class_name} are not Registered!")
            fa_subs = [i[0] for i in b]

            a, b = db.runQuery(f"SELECT COUNT(*) FROM {class_name.lower()}")
            class_count = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '1'")
            count_b1 = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '2'")
            count_b2 = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM {class_name.lower()} WHERE BATCH = '3'")
            count_b3 = int(b[0][0])

            if not subject in fa_subs:
                raise Exception(
                    f"Subject {subject} is not Registered for Class {class_name} and Semester {sem}.")

            # Lectures --------------------------------------------------------------
            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'TH'")

            taken_lectures = int(int(b[0][0])/class_count)
            

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")
            attended_lectures = round(int(b[0][0])/class_count)

            # Practicals --------------------------------------------------------------
            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}1'")
            b1_taken = int(int(b[0][0])/count_b1)

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}2'")
            b2_taken = int(int(b[0][0])/count_b2)

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}3'")
            b3_taken = int(int(b[0][0])/count_b3)

            # a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}1' AND AMS_STATUS ='1'")
            # b1_attended = int(b[0][0])

            # a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}2' AND AMS_STATUS ='1'")
            # b2_attended = int(b[0][0])

            # a,b = db.runQuery(f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND BATCH = '{div.upper()}3' AND AMS_STATUS ='1'")
            # b3_attended = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR'")
            taken_practicals = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_TYPE = 'PR' AND AMS_STATUS = '1'")
            attended_practicals = int(b[0][0])

            if taken_lectures <= 0:
                TH_PER = float("100.00")
            else:
                TH_PER = float("{:.2f}".format(
                    (attended_lectures/taken_lectures)*100))

            if taken_practicals <= 0:
                PR_PER = float("100.00")
            else:
                PR_PER = float("{:.2f}".format(
                    (attended_practicals/taken_practicals)*100))

            AVG = float("{:.2f}".format((TH_PER+PR_PER)/2))

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%'")
            overall_taken = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND SUBJECT = '{subject}' AND STUDENT_UID LIKE '%{class_name}%' AND AMS_STATUS = '1'")
            overall_attened = int(b[0][0])

            if overall_taken <= 0:
                overall_per = float("100.00")
            else:
                overall_per = float("{:.2f}".format(
                    (overall_attened/overall_taken)*100))

            chart1 = [overall_per, float("{:.2f}".format(100.00-overall_per))]

            sendData = [taken_lectures, TH_PER, b1_taken,
                        b2_taken, b3_taken, PR_PER, overall_per]

            this_subject = [int(AVG), int(TH_PER), int(PR_PER)]

            # forCompare
            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH'")
            cmp_taken_TH = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'TH' AND AMS_STATUS = '1'")
            cmp_attended_TH = int(b[0][0])

            cmp_TH_PER = float("{:.2f}".format(
                (cmp_attended_TH/cmp_taken_TH)*100))

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR'")
            cmp_taken_PR = int(b[0][0])

            a, b = db.runQuery(
                f"SELECT COUNT(*) FROM amscore WHERE CRT_DATE BETWEEN '{from_date}' AND '{to_date}' AND AMS_TYPE = 'PR' AND AMS_STATUS = '1'")
            cmp_attended_PR = int(b[0][0])

            cmp_PR_PER = float("{:.2f}".format(
                (cmp_attended_PR/cmp_taken_PR)*100))

            cmp_AVG = float("{:.2f}".format((cmp_TH_PER+cmp_PR_PER)/2))

            cmp_subject = [cmp_AVG, cmp_TH_PER, cmp_PR_PER]

            lineChart = zip(this_subject, cmp_subject)

            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'subs': subs,
                'sendData': sendData,
                'chart1': chart1,
                'lineChart': lineChart,
                'year': year,
                'sem': sem,
                'div': div,
                'subject': subject,
                'from_date': from_date,
                'to_date': to_date,
                'form_submit': True,
                'err': False,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, 'SAMS2_SUB_ATT.html', params)
        except Exception as e:
            params = {
                'username': username,
                'type': usertype,
                'notifications': notifications,
                'subs': subs,
                'year': year,
                'sem': sem,
                'div': div,
                'subject': subject,
                'from_date': from_date,
                'to_date': to_date,
                'form_submit': True,
                'err': True,
                'error_data': e,
                'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
            }
            return render(request, 'SAMS2_SUB_ATT.html', params)
