from django.shortcuts import render, redirect
import os
from django.conf import settings
from django.http import HttpResponse, JsonResponse
import pandas as pd
import io
import json
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, PageBreak
import hashlib
from django.contrib.sessions.models import Session
import pymysql
# Dynamic Database Connection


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


# Global variable for Database Operation
dataoperation = ''

# Golbal Functions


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
# Golbal Functions


# Home Page ---------------------------------- START
def ACADX_ADMIN_HOME(request):
    parms = {
        'dbname': request.session.get('database'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

    }
    return render(request, 'ACADX_ADMIN/home.html', parms)


def ACADX_ADMIN_LOGOUT(request):
    Session.objects.all().delete()
    return redirect('/ACADX_ADMIN/')


def REDIRECT_TO_OPTION(request):
    operation = request.POST['optionname']
    if operation == 'CLASS_CONTROL':
        parms = {
            'dbname': request.session.get('database'),
            'classes': readJSON('acadx.json', 'class'),
            'divs': readJSON('acadx.json', 'division'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

        }
        return render(request, 'ACADX_ADMIN/class_control.html', parms)
    elif operation == 'DATABASE_OPERATION':
        return redirect('/ACADX_ADMIN/DATABASE_OPERATION/')
    return render(request, 'ACADX_ADMIN/home.html')


def CLASS_CONTROL(request):
    parms = {
        'dbname': request.session.get('database'),
        'classes': readJSON('acadx.json', 'class'),
        'divs': readJSON('acadx.json', 'division'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

    }
    return render(request, 'ACADX_ADMIN/class_control.html', parms)
# Home Page ---------------------------------- END


# Class Constrol ---------------------------------- START

def index(request):
    params = {
        'databases': readJSON('acadx.json', 'database'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

    }
    return render(request, 'ACADX_ADMIN/auth.html', params)


def AUTH_ADMIN(request):
    password = request.POST.get('adminpassword')
    uname = request.POST.get('adminusername')
    database = request.POST.get('year')
    if database is not None:
        database = request.POST.get('year')
        request.session['database'] = database
        global dataoperation
        dataoperation = DatabaseOperations(database)

    admin_username = readJSON('config.json', 'ADMIN_USERNAME')
    admin_password = readJSON('config.json', 'ADMIN_PASSWORD')
    dept = readJSON('config.json', 'dept')
    request.session['dept'] = dept
    hashPass = hashlib.sha256(password.encode()).hexdigest()
    if uname == 'ADMIN' and hashPass == admin_password:
        params = {
            'dbname': request.session.get('database'),
            'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

        }
        return render(request, 'ACADX_ADMIN/home.html', params)
    else:
        return redirect('/ACADX_ADMIN/')


def ISCLASSPRESENT(request):
    global dataoperation
    if request.method == 'GET':
        value1 = request.GET.get('year')
        value2 = request.GET.get('div')
        classname = value1 + request.session.get('dept') + value2
        request.session['classname'] = classname
        dataoperation = DatabaseOperations(request.session.get('database'))
        a, b = dataoperation.runQuery(f"SELECT * FROM {classname.lower()}")
        if a:
            request.session['studentData'] = b
            x, y = dataoperation.runQuery(
                f"SELECT column_name FROM information_schema.columns WHERE table_schema = '{dataoperation.getDBInfo().lower()}'AND table_name = '{classname.lower()}';")

            tbColumns = []
            for tp in y:
                tbColumns.append(tp[0])

            request.session['columnList'] = tbColumns
        returnJson = {
            'result': a,
            'classname': classname.upper(),
            'studentData': request.session.get('studentData')
        }

        return JsonResponse(returnJson)

    return JsonResponse({'error': 'Invalid request'}, status=400)


def DOWNLOAD_DETAILS(request):
    data = request.session.get('studentData')
    cols = request.session.get('columnList')
    classname = request.session.get('classname')
    df = pd.DataFrame(data, columns=cols)
    excel_buffer = io.BytesIO()
    with pd.ExcelWriter(excel_buffer, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False)
    excel_buffer.seek(0)

    response = HttpResponse(
        excel_buffer, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename={classname.upper()}.xlsx'

    return response


def DELETE_CLASS(request):
    classname = request.session.get('classname')
    x, y = dataoperation.runQuery(f"DROP TABLE {classname.lower()}")
    return JsonResponse({'result': "Class Deleted!"})


def CREATE_CLASS(request):
    year = request.GET['year']
    div = request.GET['div']
    classname = f"{year}{request.session.get('dept')}{div}".lower()
    a, b = dataoperation.runQuery(
        f"CREATE TABLE {classname.lower()} (ROLL_NO int(3), FULL_NAME varchar(256), ENROLLMENT varchar(20), STUDENT_UID varchar(256), BATCH varchar(1), STUDENT_CONTACT varchar(15), PARENT_CONTACT varchar(15))")
    return JsonResponse({'result': "Class Created!"})


def UPDATE_OR_APPEND_CALSS(request):
    data = request.GET.get('stdData')
    operation = request.GET.get('operation')
    stdData = json.loads(data)
    if operation == '0':
        classname = request.session.get('classname')
        student_login_delete_query = f"DELETE FROM student_login_data WHERE CLASS = '{classname.lower()}'"
        a, b = dataoperation.runQuery(student_login_delete_query)
        x, y = dataoperation.runQuery(f"DELETE FROM {classname.lower()} WHERE 1")
        for i in stdData:
            student = stdData[str(i)]
            uid = (f"SD{request.session.get('dept')}" +
                   str(student['ENROLLMENT']) + str(classname)).upper()
            roll = str(student['ROLL_NO'])
            fullname = str(student['FULL_NAME'])
            enroll = str(student['ENROLLMENT'])
            batch = str(student['BATCH'])
            studentContactNo = str(student['STUDENT_CONTACT'])
            parentContactNo = str(student['PARENT_CONTACT'])
            query = f"INSERT INTO {classname.lower()} VALUES('{roll}','{fullname}','{enroll}','{uid}','{batch}','{studentContactNo}', '{parentContactNo}')"
            a, b = dataoperation.runQuery(query)
            student_login_data_query = f"INSERT INTO `student_login_data` VALUES('{enroll}','{fullname}','{enroll}','1577','{classname.upper()}')"
            a, b = dataoperation.runQuery(student_login_data_query)
        return JsonResponse({'dbname': "Data is Updated!"})
    else:
        classname = request.session.get('classname')
        for i in stdData:
            student = stdData[str(i)]
            uid = f"SD{request.session.get('dept')}" + str(student['ENROLLMENT'])
            roll = str(student['ROLL_NO'])
            fullname = str(student['FULL_NAME'])
            enroll = str(student['ENROLLMENT'])
            batch = str(student['BATCH'])
            studentContactNo = str(student['STUDENT_CONTACT'])
            parentContactNo = str(student['PARENT_CONTACT'])
            query = f"INSERT INTO {classname.lower()} VALUES('{roll}','{fullname}','{enroll}','{uid}','{batch}','{studentContactNo}', '{parentContactNo}')"
            a, b = dataoperation.runQuery(query)
            student_login_data_query = f"INSERT INTO `student_login_data` VALUES('{enroll}','{fullname}','{enroll}','1577','{classname.upper()}')"
            a, b = dataoperation.runQuery(student_login_data_query)
        parms = {
            'dbname': "Data is Updated!",
        }
        return JsonResponse(parms)
    parms = {
        'dbname': request.session.get('database'),
    }
    return JsonResponse(parms)


def generate_pdf(data):
    buffer = io.BytesIO()

    # Create a PDF document
    doc = SimpleDocTemplate(buffer, pagesize=landscape(letter))
    elements = []

    # Define table parameters
    table_style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
                              ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                              ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                              ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                              ('BOTTOMPADDING', (0, 0), (-1, 0), 5),
                              ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                              ('GRID', (0, 0), (-1, -1), 1, colors.black)])

    style = getSampleStyleSheet()
    style.add(ParagraphStyle(name='Center', alignment=1))

    # Define table header and data
    headers = ["Roll Number", "Full Name", "Enrollment No.",
               "Student UID", "Batch", "Student Contact", "Parent Contact"]
    data_formatted = [headers] + data

    # Create a table
    table = Table(data_formatted)

    # Add style to table
    table.setStyle(table_style)

    # Add table to elements
    elements.append(table)

    # Build the PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer


def PDF_VIEW(request):
    data = request.session.get('studentData')
    buffer = generate_pdf(data)

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="students.pdf"'
    return response

# Class Constrol ---------------------------------- END


# Database Backup -------------------------------- START
def DATABASE_OPERATION(request):
    parms = {
        'databases': readJSON('acadx.json', 'database'),
        'priority_database': readJSON('acadx.json', 'priority_database'),
        'dbname': request.session.get('database'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

    }
    return render(request, 'ACADX_ADMIN/database_operation.html', parms)


def SET_DATABASE_PRIORITY(request):
    db = request.GET.get('dbname')
    writeJSON('acadx.json', 'priority_database', db)
    return JsonResponse({'result': f"Priority database set to {db}"})


def CREATE_NEW_DATABSE(request):
    newdbname = request.GET.get('newdbname')
    if newdbname in readJSON('acadx.json', 'database'):
        parms = {
            'result': f"Database {newdbname} is Already Exist!",
        }
        return JsonResponse(parms)
    else:
        global dataoperation
        
        query = f"SELECT 1 FROM information_schema.tables WHERE table_schema = '{newdbname.lower()}' LIMIT 1;"
        a, b = dataoperation.runQuery(query)
        dataoperation.runQuery(f"CREATE DATABASE {newdbname.lower()};")
        data = readJSON('acadx.json', 'database')
        data.append(newdbname)
        writeJSON('acadx.json', 'database', data)
        parms = {
            'result': f"Database {newdbname} is Created Successfully!",
        }
        return JsonResponse(parms)


def DROP_DATABASE(request):
    global dataoperation
    dbname = request.GET.get('dbname')
    passkey = request.GET.get('passkey')
    if dbname != "erp_core":
        data = readJSON('acadx.json', 'database')
        data.remove(dbname)
        writeJSON('acadx.json', 'database', data)
        dataoperation.runQuery(f"DROP DATABASE {dbname.lower()}")
        return JsonResponse({'result': "Database Deleted Successfully!"})
    else:
        return JsonResponse({'result': "You can not Delete Base Database!"})


def COPY_DATABASE(request):
    src = request.GET.get('src')
    des = request.GET.get('des')

    # Retriving Data from Source
    a, src_tables = dataoperation.runQuery(
        f"SELECT table_name FROM information_schema.tables WHERE table_schema = '{src.lower()}';")

    desCursor = DatabaseOperations(des)

    for table in src_tables:
        table_name = table[0]
        a, b = desCursor.runQuery(f"DROP TABLE {table_name.lower()}")
        a, b = desCursor.runQuery(
            f"CREATE TABLE {table_name.lower()} AS SELECT * FROM {src.lower()}.{table_name.lower()};")
    return JsonResponse({'result': "Database Backup Sucessful!"})


# Database Backup -------------------------------- END


# Subject Control -------------------------------- START
def SUBJECT_CONTROL(request):
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    a, b = dataoperation.runQuery(
        f"SELECT table_name FROM information_schema.tables WHERE table_name LIKE '%fa{request.session.get('dept').lower()}%' AND table_schema = '{request.session.get('database').lower()}';")

    faAvil = []
    for i in b:
        faAvil.append(i[0].upper())
    parms = {
        'databases': readJSON('acadx.json', 'database'),
        'division': readJSON('acadx.json', 'division'),
        'semester': readJSON('acadx.json', 'semester'),
        'dbname': request.session.get('database'),
        'dept': request.session.get('dept'),
        'fas': faAvil,
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),

    }
    return render(request, 'ACADX_ADMIN/subject_control.html', parms)


def ISFAPRESENT(request):
    tbname = request.GET.get('tbname')
    request.session['tbname'] = tbname.upper()
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    a, b = dataoperation.runQuery(f"SELECT * FROM {tbname.lower()}")
    if a:
        json_data = json.dumps(b)
        return JsonResponse({"status": a, "tbname": tbname.upper(), "data": json_data})
    else:
        return JsonResponse({"status": a, "tbname": tbname.upper()})


def CREATE_NEW_FA(request):
    tbname = request.GET.get('tbname')
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    try:
        a,b = dataoperation.runQuery("DROP TABLE IF EXISTS " + tbname.lower())
        a, b = dataoperation.runQuery(
            f"CREATE TABLE {tbname.lower()} (SUBJECT_CODE varchar(256), SUBJECT_NAME varchar(256), SUBJECT_FULL_NAME varchar(256),SUBJECT_FACULTY varchar(256), PR1_FACULTY varchar(256), PR2_FACULTY varchar(256), PR3_FACULTY varchar(256))")
        return JsonResponse({"status": True, "tbname": tbname.upper()})
    except Exception as e:
        return JsonResponse({"status": False, "tbname": tbname.upper()})
        


def DELETE_FA(request):
    tbname = request.GET.get('tbname')
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    try:
        a, b = dataoperation.runQuery(f"DROP TABLE {tbname.lower()}")
        return JsonResponse({"status": True, "tbname": tbname.upper()})
    except Exception as e:
        return JsonResponse({"status": False, "tbname": tbname.upper(), "err": str(e)})

def UPLOAD_EXCEL_UPDATE_FA(request):
    raw_body = request.body.decode('utf-8')
    data = json.loads(raw_body)
    tbname = request.session.get('tbname')
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    try:
        for i in range(len(data)):
            ls = data[str(i)].values()
            patch = ""
            for j in ls:
                patch += f"'{j}',"
            a, b = dataoperation.runQuery(
                f"INSERT INTO {tbname.lower()} VALUES({patch[:-1]})")
        return JsonResponse({"status": True})
    except Exception as e:
        return JsonResponse({"status": False, "err": str(e)})
# Subject Control -------------------------------- END


def CENTRAL_SUBJECT_MANAGEMENT(request):
    params = {
        'dbname': request.session.get('database'),
        'dept': request.session.get('dept'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
    }
    return render(request, "ACADX_ADMIN/subject_management.html", params)


def CHECK_CENTRAL_SUBJECT_TABLE(request):
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    a, b = dataoperation.runQuery("SELECT * FROM centralsubject")
    if a:
        return JsonResponse({"empty": False, "data": json.dumps(b)})
    else:
        return JsonResponse({"empty": True})


def CLEAR_CENTRAL_SUBJECT_DATA(request):
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    if (request.session.get('database') == readJSON('acadx.json', 'base_database')):
        return JsonResponse({"status": False, "err": "Can not Perform Operation on Base Database"})
    else:
        a, b = dataoperation.runQuery("DELETE FROM centralsubject WHERE 1")
        if a:
            return JsonResponse({"status": True, })
        else:
            return JsonResponse({"status": False, "err": "Error Occured While Executing Operation"})


def UPLOAD_EXCEL_UPDATE_CENTRAL(request):
    raw_body = request.body.decode('utf-8')
    data = json.loads(raw_body)
    tbname = 'centralsubject'
    global dataoperation
    dataoperation = DatabaseOperations(request.session.get('database'))
    if (request.session.get('database') == readJSON('acadx.json', 'base_database')):
        return JsonResponse({"status": False, "err": "Can not Modify Base Data!"})

    for i in range(len(data)):
        patch = ""
        for j in data[str(i)].values():
            patch += f"'{j}',"
        a, b = dataoperation.runQuery(
            f"INSERT INTO {tbname.lower()} VALUES({patch[:-1]})")
    return JsonResponse({"status": a, "err": "Error While Uploading Data!"})


# USER CONTROL -------------------------------- START
def USER_CONTROL(request):
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery(f"SELECT * FROM prlhodfala")
    params = {
        'dbname': request.session.get('database'),
        'dept': request.session.get('dept'),
        'cred_data': b,
        'user_types': readJSON('config.json', 'USER_TYPE'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        
    }
    return render(request, "ACADX_ADMIN/user_control.html", params)


def SHOW_USER_INFO(request):
    data = json.loads(request.body)
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery(
        f"SELECT * FROM prlhodfala WHERE USERNAME = '{data.get('username')}'")
    return JsonResponse({'allinfo': list(b[0])})


def SHOW_CRED_INFO(request):
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery("SELECT UID,USERNAME,PASSWORD FROM prlhodfala")
    if a:
        return JsonResponse({"empty": False, "data": json.dumps(b)})
    else:
        return JsonResponse({"empty": True})


def CHECK_AVAILABLE_USERNAME(request):
    uname = request.GET.get('uname')
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery(f"SELECT * FROM prlhodfala WHERE USERNAME = '{uname}'")
    status = len(b) == 0
    return JsonResponse({"status": not status})


def CREATE_NEW_USER(request):
    data = json.loads(request.body)
    new_username = data.get('username')
    new_password = data.get('password')
    new_usertype = data.get('enteredUserType')
    dept = readJSON('config.json', 'dept')

    UID = "DYCP"+new_usertype.upper()+dept.upper()+new_username

    passWithSalt = str(new_password) + "ACADX_BY_TN"

    hashPass = hashlib.sha256(passWithSalt.encode()).hexdigest()

    db = DatabaseOperations(request.session.get('database'))
    try:
        a, b = db.runQuery(
            f"INSERT INTO prlhodfala VALUES('{UID}','{new_username}','{hashPass}','','')")
        return JsonResponse({'status': True})
    except Exception as e:
        return JsonResponse({'status': False})


def DELETE_USER(request):
    data = json.loads(request.body)
    username = data.get('username')
    db = DatabaseOperations(request.session.get('database'))
    try:
        a, b = db.runQuery(
            f"DELETE FROM prlhodfala WHERE USERNAME='{username}'")
        return JsonResponse({'status': True})
    except Exception as e:
        return JsonResponse({'status': False})
# USER CONTROL -------------------------------- END

# STUDENT MANAGEMENT -------------------------------- START


def STUDENT_MANAGEMENT(request):
    params = {
        'databases': readJSON('acadx.json', 'database'),
        'priority_database': readJSON('acadx.json', 'priority_database'),
        'dbname': request.session.get('database'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        
    }
    return render(request, "ACADX_ADMIN/student_management.html", params)


def CHECK_STUDENT_USER(request):
    enroll = request.GET.get('enrollment')
    db = DatabaseOperations(request.session.get('database'))
    try:
        a, b = db.runQuery(
            f"SELECT NAME,USERNAME,PASSWORD,CLASS FROM student_login_data WHERE USERNAME = '{enroll}'")
        if a:
            if len(b) > 0:
                data = b[0]
                std_rest_enroll = b[0][1]
                request.session['reset_enroll'] = std_rest_enroll
                request.session['reset_class'] = b[0][3]
                params = {
                    'err': False,
                    'data': list(data)
                }
                return JsonResponse(params)
            else:
                raise Exception("User Not Found!")
        else:
            raise Exception("User Not Found!")
    except:
        params = {
            'err': True,
            'data': 'User Not Found!'
        }
    return JsonResponse(params)


def PASSWORD_RESET(request):
    enroll = request.session.get('reset_enroll')
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery(
        f"UPDATE student_login_data SET PASSWORD = '1577' WHERE USERNAME = '{enroll}'")
    if a:
        return JsonResponse({'err': False, 'enroll': enroll})
    else:
        return JsonResponse({'err': True})
# STUDENT MANAGEMENT -------------------------------- START


def SEE_STUDENT_IN_TABLE(request):
    enroll = request.GET.get('enroll')
    db = DatabaseOperations(request.session.get('database'))
    matching_tables = []
    try:
        a, b = db.runQuery("SHOW TABLES")
        tables = b

        # Array to store table names

        # Iterate over each table
        for table in tables:
            table_name = table[0]

            # Query to get column names for the current table
            a, b = db.runQuery(f"SHOW COLUMNS FROM {table_name}")

            columns = b
            # Check each column for the enrollment number
            for column in columns:
                column_name = column[0]
                if not column_name == 'BY' and not column_name == 'T.E_MAX':
                    query = f"SELECT COUNT(*) FROM {table_name.lower()} WHERE {column_name} = {enroll}"
                    a, b = db.runQuery(query)
                    result = b[0]
                else:
                    result = []
                try:
                    if result[0] > 0:
                        matching_tables.append(table_name)
                        break
                except IndexError:
                    pass
    except Exception as err:
        return JsonResponse({'err': True})

    final_list = []
    classname = str(request.session.get('reset_class')).lower()
    for tb in matching_tables:
        final_name = str(tb).replace(f'{classname}', '')
        if len(final_name) == 0:
            final_name = 'OWN CLASS'
        final_list.append(final_name.upper())

    return JsonResponse({'err': False, 'tables': final_list})


# DNOC MANAGEMENT -------------------------------- START
def DNOC_MANAGEMENT(request):
    params = {
        'databases': readJSON('acadx.json', 'database'),
        'priority_database': readJSON('acadx.json', 'priority_database'),
        'dbname': request.session.get('database'),
        'classes': readJSON('acadx.json', 'class'),
        'divs': readJSON('acadx.json', 'division'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        
    }
    return render(request, "ACADX_ADMIN/dnoc_management.html", params)


def CHECK_DNOC_STATUS(request):
    year = request.GET.get('year')
    div = request.GET.get('div')
    sem = request.GET.get('sem')
    dept = readJSON('config.json', 'dept')
    class_name = (year+dept+div).upper()
    request.session['dnoc_class_name'] = class_name
    dnoc_table = (year+dept+sem+div+"noc").upper()
    fa_table = ("fa"+dept+sem+div).upper()

    request.session['dnoc_table_name'] = dnoc_table
    db = DatabaseOperations(request.session.get('database'))
    a, b = db.runQuery(f"SELECT * FROM {dnoc_table.lower()}")
    dnoc_status = a
    sub = []
    if a:
        a, b = db.runQuery(f"SELECT SUBJECT_NAME FROM {fa_table.lower()}")
        if a:
            for data in b:
                sub.append(data[0])
        else:
            sub = ["Subject's are not Registered Yet!"]
    else:
        a, b = db.runQuery(f"SELECT SUBJECT_NAME FROM {fa_table.lower()}")
        if a:
            for data in b:
                sub.append(data[0])
        else:
            sub = ["Subject's are not Registered Yet!"]

    all_subject = ", ".join(sub)
    if all_subject == "Subject's are not Registered Yet!":
        subject_reg_status = False
    else:
        subject_reg_status = True

    request.session['dnoc_subject'] = sub
    params = {
        'subject_reg_status' : subject_reg_status,
        'subject_list': all_subject,
        'class_name': class_name + ' | Semeseter ' + sem,
        'status': dnoc_status
    }
    return JsonResponse(params)


def DROP_DNOC_DATA(request):
    db = DatabaseOperations(request.session.get('database'))
    dnoc_table_name = request.session.get('dnoc_table_name')
    try:
        a, b = db.runQuery(f"DROP TABLE {dnoc_table_name.lower()}")
        params = {
            'status': True,
            'msg': "DNOC Data Deleted!",
        }
        return JsonResponse(params)
    except Exception as e:
        params = {
            'status': False,
            'msg': f"Error Occured While Deleting DNOC Data",
        }
        return JsonResponse(params)

def CREATE_DNOC_DATA(request):
    db = DatabaseOperations(request.session.get('database'))
    dnoc_table_name = request.session.get('dnoc_table_name')
    dnoc_subject = request.session.get('dnoc_subject')
    dnoc_class_name = request.session.get('dnoc_class_name')

    a, b = db.runQuery(f"SELECT * FROM {dnoc_class_name.lower()}")
    if a:
        try:
            patch = ""
            status_patch = ""
            for sub in dnoc_subject:
                patch += f"{sub} int, "
                status_patch += f"'0', "

            creation_query = f"CREATE TABLE {dnoc_table_name.lower()} (ROLL_NO varchar(256), ENROLLMENT_NO varchar(256), STUDENT_NAME varchar(256), {patch}MASTER_STATUS varchar(4))"

            check, base = db.runQuery(creation_query)
            if not check:
                Msg = "Creation of DNOC Fails!"

            std_data = b
            for b in std_data:
                insertionQuery = f"INSERT INTO {dnoc_table_name.lower()} VALUES ('{b[0]}','{b[2]}','{b[1]}', {status_patch}'1000')"
                check, base = db.runQuery(insertionQuery)

            Msg = "DNOC Created Successfully!"
        except:
            Msg = "Creation of DNOC Fails!"
            a = False
            params = {
                'status': a,
                'msg': Msg,
            }
            return JsonResponse(params)
    else:
        Msg = f"{dnoc_class_name} Class Not Found!"
    params = {
        'status': a,
        'msg': Msg,
    }
    return JsonResponse(params)

# DNOC MANAGEMENT -------------------------------- END
def ATTENDACE_MANAGEMENT(request):
    params = {
        'databases': readJSON('acadx.json', 'database'),
        'priority_database': readJSON('acadx.json', 'priority_database'),
        'dbname': request.session.get('database'),
        'LOW_ATT_PER': readJSON('acadx.json', 'LOW_ATT_PER'),
        'CDN' : os.getenv('CDN_URL', 'https://cdn.jsdelivr.net/gh/tusharneje-07/acadx-public@main/2025.06.19/assets/'),
        
    }
    return render(request, "ACADX_ADMIN/attendace_control.html", params)

def SET_ATTENDANCE_LIMIT(request):
    data = json.loads(request.body)
    new_limit = data.get('low_per')
    writeJSON("acadx.json", "LOW_ATT_PER", int(new_limit))
    params = {
        'databases': readJSON('acadx.json', 'database'),
        'priority_database': readJSON('acadx.json', 'priority_database'),
        'dbname': request.session.get('database'),
        'LOW_ATT_PER': readJSON('acadx.json', 'LOW_ATT_PER'),
    }
    return JsonResponse(params)