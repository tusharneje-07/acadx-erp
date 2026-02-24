from django.shortcuts import render
from django.shortcuts import redirect
import pymysql
import json
import pandas as pd
from io import StringIO
from django.http import HttpResponse, JsonResponse
from bs4 import BeautifulSoup
import math
import io
import os
import json
from django.conf import settings


def textSemester(n):
    ordinal_numbers = {
        1: "First",
        2: "Second",
        3: "Third",
        4: "Fourth",
        5: "Fifth",
        6: "Sixth"
    }

    return ordinal_numbers.get(int(n), "Number out of range")

# JSON READ AND WRITE - START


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
# JSON READ AND WRITE - END


def index(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
             'dept': request.session.get(f'{sec_key}_dept'),
             'usertype': request.session.get(f'{sec_key}_usertype'),
             }
    return render(request, 'SASM/SASM.html', parms)


def DFORMAT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    parms = {
        'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "NO",
        'formcontrol': 'F1',
        'formats': readJSON('acadx.json', 'marking_formats'),
        'division': readJSON('acadx.json', 'division'),
        'classes': readJSON('acadx.json', 'class'),
    }
    return render(request, 'SASM/SASMD3.html', parms)


def FORMAT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.method == 'POST':
        postData = request.POST
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            try:
                cursor.execute(
                    f"SELECT * FROM centralsubject where USERNAME = '{request.session.get(f'{sec_key}_username')}' AND SUBJECT_CODE = '{postData['F1SUBJECTCODE']}'")

                queryData = cursor.fetchall()
                if len(queryData) == 0:
                    raise Exception(
                        f"SASM_ERROR : 01 | Subject {postData['F1SUBJECTCODE']} is not registered under the username {request.session.get(f'{sec_key}_username')}.")
                request.session[f'{sec_key}_DFORMAT'] = postData['F1FORMAT']
                request.session[f'{sec_key}_F1SEM'] = postData['F1SEM']
                request.session[f'{sec_key}_SASM_SUBJECT_CODE'] = postData['F1SUBJECTCODE']
                request.session[f'{sec_key}_SASM_SUBJECT'] = queryData[0][1]
                request.session[f'{sec_key}_SASM_SUBJECT_FULLNAME'] = queryData[0][2]
                request.session[f'{sec_key}_SASM_SUBJECT_FACULTY'] = queryData[0][3]
                request.session[f'{sec_key}_SEM'] = postData['F1SEM']
                request.session[f'{sec_key}_DIV'] = postData['F1DIV']
                request.session[f'{sec_key}_YEAR'] = postData['F1YEAR']
            except Exception as e:
                e = str(e)
                code = e.split('|')[0]
                msg = e.split('|')[1]
                parms = {
                    'code': code,
                    'msg': msg
                }
                cursor.close()
                return render(request, 'SASM/SASMERROR.html', parms)
            tableName = postData['F1YEAR'] + \
                request.session.get(f'{sec_key}_dept') + postData['F1DIV']
            request.session[f'{sec_key}_SELECTEDCLASS'] = tableName.upper()
            try:
                cursor.execute(
                    f"SELECT ROLL_NO,FULL_NAME,ENROLLMENT FROM {tableName.lower()}")
            except:
                tableName = tableName.upper()
                raise Exception(
                    f"SASM_ERROR : 03 | The SASM service for class {tableName} is currently unavailable.")
            studentList = []
            for row in cursor.fetchall():
                singleStd = {"rollNo": "", "enrollmentNo": "", "name": ""}
                singleStd["rollNo"] = str(row[0])
                singleStd["name"] = row[1]
                singleStd["enrollmentNo"] = row[2]
                studentList.append(singleStd)

            request.session[f'{sec_key}_STUDENT_LIST'] = studentList
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'formcontrol': 'F1F2',
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'formats': readJSON('acadx.json', 'marking_formats'),
                     'division': readJSON('acadx.json', 'division'),
                     'classes': readJSON('acadx.json', 'class'),
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'F1YEAR' : request.session.get(f'{sec_key}_YEAR'),
                     'F1DIV' : request.session.get(f'{sec_key}_DIV'),
                     'F1SEM' : int(request.session.get(f'{sec_key}_SEM')) % 2 == 0,
                     'F1SUBJECTCODE' : request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'F1FORMAT' : request.session.get(f'{sec_key}_DFORMAT'),
                     }
            cursor.close()
            return render(request, 'SASM/SASMD3.html', parms)

        except Exception as e:
            e = str(e)
            msg = ""
            code = e
            parms = {
                'code': e,
                'msg': msg
            }
            cursor.close()
            return render(request, 'SASM/SASMERROR.html', parms)


def SELECT_STUDENT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.method == 'POST' and request.session.get(f'{sec_key}_DFORMAT') == 'D3' or request.session.get(f'{sec_key}_DFORMAT') == 'K3':
        postData = request.POST
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            request.session[f'{sec_key}_STUDENT_ROLLNO'] = postData['F2ROLLNO']
            request.session[f'{sec_key}_STUDENT_ENROLLMENT'] = postData['F2ENROLLMENT']
            request.session[f'{sec_key}_STUDENT_FULLNAME'] = postData['F2FULLNAME']
            sscode = request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')
            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({sscode})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
            print("Getting here--------------")
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat
            try:
                cursor.execute(
                    f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '0'")
                queryData = cursor.fetchall()
            except Exception as e:
                raise Exception(
                    f"SASM_ERROR : 02 | The subject format ({request.session.get(f'{sec_key}_DFORMAT')}) provided is not registered. Please kindly register your subject before proceeding.")

            totalPracticals = int(queryData[0][1])
            request.session[f'{sec_key}_TOTAL_PRACTICAL_COUNT'] = totalPracticals
            maxMarks = queryData[0][2]
            minMarks = queryData[0][3]

            request.session[f'{sec_key}_minMarks'] = int(minMarks)
            request.session[f'{sec_key}_maxMarks'] = int(maxMarks)

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{request.session.get(f'{sec_key}_STUDENT_ROLLNO')}'")
            stdData = cursor.fetchall()[0]
            stdMarks = stdData[4:len(stdData)-2]

            if request.session.get(f'{sec_key}_DFORMAT') == 'K3':
                last2Fields = list(stdData[len(stdData)-3:])
            else:
                last2Fields = list(stdData[len(stdData)-2:])

            number_list = [i for i in range(1, totalPracticals+1)]
            sendData = zip(stdMarks, number_list)

            # TABLE DATA SENDING FROM HERE WITH DATABASE CONNECTION

            TB_Course = request.session.get(f'{sec_key}_SASM_SUBJECT')
            TB_CourseCode = request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')
            TB_Faculty = request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY')
            TB_Semester = request.session.get(f'{sec_key}_SEM')
            TB_NumberOfPracticals = len(number_list)
            TB_NumberList = number_list
            if request.session.get(f'{sec_key}_DFORMAT') == 'K3':
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 7
            else:
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 6

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} WHERE ROLL_NO <> '0'")
            TB_StudentData = cursor.fetchall()

            # TABLE DATA SENDING END

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 25")
            MARK25 = cursor.fetchall()
            MARK25COUNT = len(MARK25)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 24")
            MARK24 = cursor.fetchall()
            MARK24COUNT = len(MARK24)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 23")
            MARK23 = cursor.fetchall()
            MARK23COUNT = len(MARK23)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 22")
            MARK22 = cursor.fetchall()
            MARK22COUNT = len(MARK22)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 22")
            MARK21 = cursor.fetchall()
            MARK21COUNT = len(MARK21)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` <= 20 and ROLL_NO <> 0")
            MARK20 = cursor.fetchall()
            MARK20COUNT = len(MARK20)

            cursor.close()
            parms = {
                'MARK25': MARK25,
                'MARK25COUNT': MARK25COUNT,
                'MARK24': MARK24,
                'MARK24COUNT': MARK24COUNT,
                'MARK23': MARK23,
                'MARK23COUNT': MARK23COUNT,
                'MARK22': MARK22,
                'MARK22COUNT': MARK22COUNT,
                'MARK21': MARK21,
                'MARK21COUNT': MARK21COUNT,
                'MARK20': MARK20,
                'MARK20COUNT': MARK20COUNT,
                'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                'dept': request.session.get(f'{sec_key}_dept'),
                'usertype': request.session.get(f'{sec_key}_usertype'),
                'err': "NO",
                'formcontrol': 'F1F2F3',
                'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                'subject': subjectName,
                'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                'totalPracticals': totalPracticals,
                'maxMarks': maxMarks,
                'minMarks': minMarks,
                'stdMarks': stdMarks,
                'sendData': sendData,
                'last2Fields': last2Fields,
                'TB_Course': TB_Course,
                'TB_CourseCode': TB_CourseCode,
                'TB_Faculty': TB_Faculty,
                'TB_Semester': textSemester(TB_Semester),
                'TB_NumberOfPracticals': TB_NumberOfPracticals,
                'TB_NumberList': TB_NumberList,
                'TB_ToatalColSpan': TB_ToatalColSpan,
                'TB_ToatalColSpanHalf': (TB_ToatalColSpan//2)+1 if (TB_ToatalColSpan//2) % 2 == 0 else (TB_ToatalColSpan//2),
                'TB_ToatalColSpanHalfp1': (TB_ToatalColSpan//2)+1,
                'TB_StudentData': TB_StudentData,
                'formats': readJSON('acadx.json', 'marking_formats'),
                'division': readJSON('acadx.json', 'division'),
                'classes': readJSON('acadx.json', 'class'),
                'format': request.session.get(f'{sec_key}_DFORMAT'),
                'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                'F1YEAR' : request.session.get(f'{sec_key}_YEAR'),
                     'F1DIV' : request.session.get(f'{sec_key}_DIV'),
                     'F1SEM' : int(request.session.get(f'{sec_key}_SEM')) % 2 == 0,
                     'F1SUBJECTCODE' : request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'F1FORMAT' : request.session.get(f'{sec_key}_DFORMAT'),
                     'ROLL_NO' : request.session.get(f'{sec_key}_STUDENT_ROLLNO'), 
            }
            return render(request, 'SASM/SASMD3.html', parms)
        except Exception as e:
            e = str(e)
            code = e
            if code == "list index out of range":
                code = "Please Select Valid Student Roll Number."
            parms = {
                'code': code
            }
            cursor.close()
            return render(request, 'SASM/SASMERROR.html', parms)

    elif request.method == 'POST' and request.session.get(f'{sec_key}_DFORMAT') == 'D5' or request.session.get(f'{sec_key}_DFORMAT') == 'K5':

        postData = request.POST
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            request.session[f'{sec_key}_STUDENT_ROLLNO'] = postData['F2ROLLNO']
            request.session[f'{sec_key}_STUDENT_ENROLLMENT'] = postData['F2ENROLLMENT']
            request.session[f'{sec_key}_STUDENT_FULLNAME'] = postData['F2FULLNAME']

            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat.lower()
            try:
                roll = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
                cursor.execute(
                    f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{roll}'")
                queryData = cursor.fetchall()
            except Exception as e:
                raise Exception(
                    f"SASM_ERROR : 02 | The subject format ({request.session.get(f'{sec_key}_DFORMAT')}) provided is not registered. Please kindly register your subject before proceeding.")
            utandMicroMarks = []
            KUT = []
            if request.session.get(f'{sec_key}_DFORMAT') == 'D5':
                for i in range(4, 10):
                    utandMicroMarks.append(queryData[0][i])
            else:
                for i in range(4, 8):
                    KUT.append(queryData[0][i])

            # TABLE DATA START
            cursor.execute(f"SELECT * FROM {subjectformat.lower()}")
            tableData = cursor.fetchall()
            # TABLE DATA END

            cursor.close()
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'subject_code': request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'formcontrol': 'D5F1F2F3',
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                     'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                     'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                     'subject': subjectName,
                     'subject_short': request.session.get(f'{sec_key}_SASM_SUBJECT'),
                     'subject_long': request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'sem': request.session.get(f'{sec_key}_F1SEM'),
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'utmax': "20" if request.session.get(f'{sec_key}_DFORMAT') == 'D5' else "30",
                     'utandMicroMarks': utandMicroMarks,
                     'KUT': KUT,
                     'tableData': tableData,
                     'formats': readJSON('acadx.json', 'marking_formats'),
                     'division': readJSON('acadx.json', 'division'),
                     'classes': readJSON('acadx.json', 'class'),
                     'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                     'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                     'F1YEAR' : request.session.get(f'{sec_key}_YEAR'),
                     'F1DIV' : request.session.get(f'{sec_key}_DIV'),
                     'F1SEM' : int(request.session.get(f'{sec_key}_SEM')) % 2 == 0,
                     'F1SUBJECTCODE' : request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'F1FORMAT' : request.session.get(f'{sec_key}_DFORMAT'),
                     'ROLL_NO' : request.session.get(f'{sec_key}_STUDENT_ROLLNO'), 
                     }
            return render(request, 'SASM/SASMD3.html', parms)
        except Exception as e:
            e = str(e)
            code = e
            parms = {
                'code': code
            }
            cursor.close()
            return render(request, 'SASM/SASMERROR.html', parms)
    else:
        e = "SASM_ERROR : 05 | An internal server error occurred at endpoint 'SELECT_STUDENT'. Please contact your administrator for assistance or try refreshing the page."
        code = e.split('|')[0]
        msg = e.split('|')[1]
        parms = {
            'code': code,
            'msg': msg
        }
        return render(request, 'SASM/SASMERROR.html', parms)


def FILLMARKS(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.method == 'POST':
        postData = request.POST
        getingMarks = list(postData.items())
        marks = getingMarks[:int(request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT'))]

        finalMarks = []

        for i in marks:
            finalMarks.append(i[1])

        stringForQuery = ""
        number_list = [i for i in range(
            1, int(request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT'))+1)]
        for i, j in zip(finalMarks, number_list):
            stringForQuery += f"`{j}`='{i}', "

        additionOfMarks = 0
        for i in finalMarks:
            additionOfMarks += int(i)

        totalPrac = request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')
        maxMarksofManual = request.session.get(f'{sec_key}_maxMarks')

        totalofTotalPrac = int(totalPrac) * int(maxMarksofManual)

        # WORKING HERE
        # firstTotalColumn = math.ceil((additionOfMarks/totalofTotalPrac)*maxMarksofManual)
        firstTotalColumn = additionOfMarks

        total = firstTotalColumn

        if maxMarksofManual == 50:
            original_numerator = math.ceil(
                (additionOfMarks/totalofTotalPrac)*maxMarksofManual)
            original_denominator = maxMarksofManual
            new_denominator = 25
            new_numerator = math.ceil(
                original_numerator * (new_denominator / original_denominator))
            temax = new_numerator
        else:
            tmaxMarks = (additionOfMarks/totalofTotalPrac)*maxMarksofManual
            if tmaxMarks > int(tmaxMarks) + 0.5:
                temax = math.ceil(
                    (additionOfMarks/totalofTotalPrac)*maxMarksofManual)
            else:
                temax = math.floor(
                    (additionOfMarks/totalofTotalPrac)*maxMarksofManual)

        stringForQuery += f"`TOTAL` = '{total}', `T.E_MAX`='{temax}' "

        subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
        subjectformat = subjectformat.lower()
        rollno = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
        
        finalQuery = f"UPDATE `{subjectformat.lower()}` SET " + stringForQuery + f" WHERE ROLL_NO = '{rollno}'"
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            cursor.execute(finalQuery)
            connection.commit()
            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat
            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '0'")
            queryData = cursor.fetchall()

            totalPracticals = int(queryData[0][1])
            request.session[f'{sec_key}_TOTAL_PRACTICAL_COUNT'] = totalPracticals
            maxMarks = queryData[0][2]
            minMarks = queryData[0][3]

            request.session[f'{sec_key}_minMarks'] = int(minMarks)
            request.session[f'{sec_key}_maxMarks'] = int(maxMarks)

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{request.session.get(f'{sec_key}_STUDENT_ROLLNO')}'")
            stdData = cursor.fetchall()[0]
            stdMarks = stdData[4:len(stdData)-2]
            if request.session.get(f'{sec_key}_DFORMAT') == 'K3':
                last2Fields = list(stdData[len(stdData)-3:])
            else:
                last2Fields = list(stdData[len(stdData)-2:])

            number_list = [i for i in range(1, totalPracticals+1)]
            sendData = zip(stdMarks, number_list)

            # TABLE DATA SENDING FROM HERE WITH DATABASE CONNECTION

            TB_Course = request.session.get(f'{sec_key}_SASM_SUBJECT')
            TB_CourseCode = request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')
            TB_Faculty = request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY')
            TB_Semester = request.session.get(f'{sec_key}_SEM')
            TB_NumberOfPracticals = len(number_list)
            TB_NumberList = number_list
            if request.session.get(f'{sec_key}_DFORMAT') == "K3":
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 7
            else:
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 6

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} WHERE ROLL_NO <> '0'")
            TB_StudentData = cursor.fetchall()

            # TABLE DATA SENDING END

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 25")
            MARK25 = cursor.fetchall()
            MARK25COUNT = len(MARK25)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 24")
            MARK24 = cursor.fetchall()
            MARK24COUNT = len(MARK24)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 23")
            MARK23 = cursor.fetchall()
            MARK23COUNT = len(MARK23)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 22")
            MARK22 = cursor.fetchall()
            MARK22COUNT = len(MARK22)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` = 22")
            MARK21 = cursor.fetchall()
            MARK21COUNT = len(MARK21)

            cursor.execute(
                f"SELECT ROLL_NO FROM {subjectformat.lower()} WHERE `T.E_MAX` <= 20 and ROLL_NO <> 0")
            MARK20 = cursor.fetchall()
            MARK20COUNT = len(MARK20)

            cursor.close()
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'formcontrol': 'F1F2F3',
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                     'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                     'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                     'subject': subjectName,
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'totalPracticals': totalPracticals,
                     'maxMarks': maxMarks,
                     'minMarks': minMarks,
                     'stdMarks': stdMarks,
                     'sendData': sendData,
                     'last2Fields': last2Fields,
                     'TB_Course': TB_Course,
                     'TB_CourseCode': TB_CourseCode,
                     'TB_Faculty': TB_Faculty,
                     'TB_Semester': textSemester(TB_Semester),
                     'TB_NumberOfPracticals': TB_NumberOfPracticals,
                     'TB_NumberList': TB_NumberList,
                     'TB_ToatalColSpan': TB_ToatalColSpan,
                     'TB_ToatalColSpanHalf': TB_ToatalColSpan//2,
                     'TB_ToatalColSpanHalfp1': (TB_ToatalColSpan//2)+1,
                     'TB_StudentData': TB_StudentData,
                     'MARK25': MARK25,
                     'MARK25COUNT': MARK25COUNT,
                     'MARK24': MARK24,
                     'MARK24COUNT': MARK24COUNT,
                     'MARK23': MARK23,
                     'MARK23COUNT': MARK23COUNT,
                     'MARK22': MARK22,
                     'MARK22COUNT': MARK22COUNT,
                     'MARK21': MARK21,
                     'MARK21COUNT': MARK21COUNT,
                     'MARK20': MARK20,
                     'MARK20COUNT': MARK20COUNT,
                     'formats': readJSON('acadx.json', 'marking_formats'),
                     'division': readJSON('acadx.json', 'division'),
                     'classes': readJSON('acadx.json', 'class'),
                     'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                     'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                     'F1YEAR' : request.session.get(f'{sec_key}_YEAR'),
                     'F1DIV' : request.session.get(f'{sec_key}_DIV'),
                     'F1SEM' : int(request.session.get(f'{sec_key}_SEM')) % 2 == 0,
                     'F1SUBJECTCODE' : request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'F1FORMAT' : request.session.get(f'{sec_key}_DFORMAT'),
                     'ROLL_NO' : request.session.get(f'{sec_key}_STUDENT_ROLLNO'), 
                     }
            return render(request, 'SASM/SASMD3.html', parms)
        except Exception as e:
            cursor.close()
            e = str(e)
            code = e
            parms = {
                'code': code
            }
            return render(request, 'SASM/SASMERROR.html', parms)


def EXCEL_EXPORT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.method == 'POST':
        postData = request.POST
        try:
            try:
                html_table = postData['tableData']
                soup = BeautifulSoup(html_table, 'html.parser')
                table = soup.find('table')

                if table is None:
                    raise ValueError("No table found in the provided HTML.")

                with StringIO() as html_buffer:
                    html_buffer.write(str(table))
                    html_buffer.seek(0)
                    df = pd.read_html(html_buffer)[0]

                # Ensure df has enough rows to slice
                if df.shape[0] <= 6:
                    raise ValueError("Not enough rows in the DataFrame to slice from row 6 onwards.")

                df = df.iloc[6:]  # Slicing rows starting from index 6
                excel_file = 'table_data.xlsx'
                df.to_excel(excel_file, index=False)

                # Use the session key for naming the file
                filenamenew = request.session.get(f'{sec_key}_SUBJECT_FORMAT', 'ExportedTable')
                with open(excel_file, 'rb') as f:
                    response = HttpResponse(
                        f.read(),
                        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                    )
                    response['Content-Disposition'] = f'attachment; filename=\"{filenamenew}.xlsx\"'
                return response
            except Exception as e:
                print(e)
                raise Exception(
                    "SASM_ERROR : 04 | An error occurred while attempting to export the Excel file. Please try again, or contact the administrator for further assistance.")
        except Exception as e:
            print(e)
            e = str(e)
            if len(e.split()) > 1:
                code = e.split('|')[0]
                msg = e.split('|')[1]
            else:
                code = e.split('|')[0]
                msg = "msg"

            if len(code) == 0:
                code = str(e)
            parms = {
                'code': code
            }
            return render(request, 'SASM/SASMERROR.html', parms)
    return render(request, 'SASM/EXPORTEXCEL.html')

# I'm HERE


def FILLD5ORK5(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.method == 'POST':
        postData = dict(request.POST)
        if request.session.get(f'{sec_key}_DFORMAT') == "K5":
            marks = list(postData.items())[:3]
        else:
            marks = list(postData.items())[:6]

        finalMarks = []
        for i in marks:
            finalMarks.append(i[1][0])

        roll = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()

            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat
            try:
                roll = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
                cursor.execute(
                    f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{roll}'")
                queryData = cursor.fetchall()
            except Exception as e:
                raise Exception(
                    f"SASM_ERROR : 02 | The subject format ({request.session.get(f'{sec_key}_DFORMAT')}) provided is not registered. Please kindly register your subject before proceeding.")

            if request.session.get(f'{sec_key}_DFORMAT') == "K5":
                finalQuery = f"UPDATE `{subjectformat.lower()}` SET `UT1`='{finalMarks[0]}',`UT2`='{finalMarks[1]}',`AVG`='{finalMarks[2]}' WHERE ROLL_NO = '{roll}'"
            else:
                finalQuery = f"UPDATE `{subjectformat.lower()}` SET `UT1`='{finalMarks[0]}',`UT2`='{finalMarks[1]}',`UTAVG`='{finalMarks[2]}',`PROJECT1`='{finalMarks[3]}',`PROJECT2`='{finalMarks[4]}',`TOTAL`='{finalMarks[5]}' WHERE ROLL_NO = '{roll}'"
            cursor.execute(finalQuery)
            connection.commit()

            # TABLE DATA START
            cursor.execute(f"SELECT * FROM {subjectformat.lower()}")
            tableData = cursor.fetchall()
            # TABLE DATA END

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{roll}'")
            queryData = cursor.fetchall()
            utandMicroMarks = []
            KUT = []
            if request.session.get(f'{sec_key}_DFORMAT') == 'D5':
                for i in range(4, 10):
                    utandMicroMarks.append(queryData[0][i])
            else:
                for i in range(4, 8):
                    KUT.append(queryData[0][i])

            cursor.close()
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'formcontrol': 'D5F1F2F3',
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                     'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                     'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                     'subject': subjectName,
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'utmax': "20" if request.session.get(f'{sec_key}_DFORMAT') == 'D5' else "30",
                     'utandMicroMarks': utandMicroMarks,
                     'KUT': KUT,
                     'subject_short': request.session.get(f'{sec_key}_SASM_SUBJECT'),
                     'subject_long': request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'sem': request.session.get(f'{sec_key}_F1SEM'),
                     'format': request.session.get(f'{sec_key}_DFORMAT'),
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'tableData': tableData,
                     'formats': readJSON('acadx.json', 'marking_formats'),
                     'division': readJSON('acadx.json', 'division'),
                     'classes': readJSON('acadx.json', 'class'),
                     'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                     'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                     'F1YEAR' : request.session.get(f'{sec_key}_YEAR'),
                     'F1DIV' : request.session.get(f'{sec_key}_DIV'),
                     'F1SEM' : int(request.session.get(f'{sec_key}_SEM')) % 2 == 0,
                     'F1SUBJECTCODE' : request.session.get(f'{sec_key}_SASM_SUBJECT_CODE'),
                     'F1FORMAT' : request.session.get(f'{sec_key}_DFORMAT'),
                     'ROLL_NO' : request.session.get(f'{sec_key}_STUDENT_ROLLNO'), 
                     }
            return render(request, 'SASM/SASMD3.html', parms)
        except Exception as e:
            e = str(e)
            parms = {
                'code': e,
                'msg': "msg"
            }
            return render(request, 'SASM/SASMERROR.html', parms)


def REGISTER_SUBJECT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')

    parms = {
        'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'format': request.session.get(f'{sec_key}_DFORMAT'),
        'formats': readJSON('acadx.json', 'marking_formats'),
        'division': readJSON('acadx.json', 'division'),
        'classes': readJSON('acadx.json', 'class'),
    }
    return render(request, 'SASM/REGISTER_SUBJECT.html', parms)


def SUBJECT_FILL(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    postData = request.POST
    year = postData['RFYEAR']
    sem = postData['RFSEM']
    div = postData['RFDIV']
    subjectCode = postData['RFSUBJECT_CODE']
    dformat = postData['RFFORMAT']
    totalPracticals = postData['RFTOTALPRAC']
    minMarks = postData['RFMINMARK']
    maxMarks = postData['RFMAXMARK']

    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database=request.session.get(f'{sec_key}_database').lower(),
        )
        cursor = connection.cursor()

        username = str(request.session.get(f'{sec_key}_username')).replace("\n", " ")
        new_string = ''.join(username.split())
        username = new_string
        cursor.execute(
            f"SELECT * FROM centralsubject WHERE SUBJECT_CODE LIKE '%{subjectCode.lower()}%' and username = '{username}'")
        queryData = cursor.fetchall()
        if len(queryData) == 0:
            raise Exception(
                f"SASM_ERROR : 01 | Subject {subjectCode.lower()} is not registered under the username {request.session.get(f'{sec_key}_username')}.")

        faTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
        faTableName = faTableName.upper()

        try:
            cursor.execute(
                f"SELECT * FROM {faTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
            if cursor.fetchall()[0][0] != subjectCode:
                tb = (year+request.session.get(f'{sec_key}_dept')+div).upper()
                raise Exception(
                    f"SASM_ERROR : 06 | The subject with code '{subjectCode}' is not registered for the {tb} class in the {faTableName}.")
        except:
            tb = (year+request.session.get(f'{sec_key}_dept')+div).upper()
            raise Exception(
                f"SASM_ERROR : 06 | The subject with code '{subjectCode}' is not registered for the {tb} class in the {faTableName}.")

        if dformat == "D3" or dformat == "K3":
            tableName = year + \
                request.session.get(f'{sec_key}_dept')+div + \
                queryData[0][1]+queryData[0][0]+dformat
            tableNameNoc = year + \
                request.session.get(f'{sec_key}_dept')+div + \
                queryData[0][1]+queryData[0][0]+'DNOC'
            patString = ""
            for i in range(1, int(totalPracticals)+1):
                p = str(i)
                patString += f"`{p}` int,"
            try:

                if dformat == "K3":
                    finalQuery = f"CREATE TABLE {tableName.lower()} (ROLL_NO varchar(3), ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), NAME varchar(256), {patString} TOTAL int,`T.E_MAX` int, STUDENT_SIGN varchar(4))"
                else:
                    finalQuery = f"CREATE TABLE {tableName.lower()} (ROLL_NO varchar(3), ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), NAME varchar(256), {patString} TOTAL int,`T.E_MAX` int)"
                cursor.execute(finalQuery)
                try:
                    finalQueryNOC = f"CREATE TABLE {tableNameNoc.lower()} (ROLL_NO varchar(3), EXAM_SEAT_NO varchar(10),ENROLLMENT_NO varchar(256), NAME varchar(256), LAB_MANUAL varchar(3), MICRO_PROJECT varchar(3), STATUS varchar(3))"
                    cursor.execute(finalQueryNOC)
                except Exception as e:
                    pass
            except Exception as e:
                raise Exception(
                    "SASM_ERROR : 07 | The subject has already been registered.")
            patchString = ""

            if dformat == "K3":
                for i in range(1, int(totalPracticals)+3):
                    patchString += "0,"

                patchString += "'',"

            else:
                for i in range(1, int(totalPracticals)+3):
                    patchString += "0,"

            finalQuery = f"INSERT INTO {tableName.lower()} VALUES ('0','{totalPracticals}','{maxMarks}','{minMarks}', {patchString[:len(patchString)-1]})"

            try:
                cursor.execute(finalQuery)
            except Exception as e:
                raise Exception(str(e))

            classname = (year+request.session.get(f'{sec_key}_dept')+div).upper()
            tableNameForInsert = year+request.session.get(f'{sec_key}_dept')+div

            cursor.execute(f"SELECT * FROM {tableNameForInsert.lower()}")
            if dformat == "K3":
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[0]}','{row[2]}','','{row[1]}',{patchString[:len(patchString)-1]})")
                    connection.commit()
            else:
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[0]}','{row[2]}','','{row[1]}',{patchString[:len(patchString)-1]})")
                    connection.commit()

            cursor.execute(f"SELECT * FROM {tableNameForInsert.lower()}")
            for row in cursor.fetchall():
                cursor.execute(
                    f"INSERT INTO {tableNameNoc.lower()} VALUES ('{row[0]}','','{row[2]}','{row[1]}','LM0','MP0','100')")
                connection.commit()

        # K4 and D4
        elif dformat == "D4" or dformat == "K4":
            tableName = year + \
                request.session.get(f'{sec_key}_dept')+div + \
                queryData[0][1]+queryData[0][0]+dformat
            className = year+request.session.get(f'{sec_key}_dept')+div

            try:
                if dformat == "K4":
                    cursor.execute(
                        f"CREATE TABLE {tableName.lower()} (ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), NAME varchar(256), MARK int)")
                else:
                    cursor.execute(
                        f"CREATE TABLE {tableName.lower()} (ENROLLMENT_NO varchar(256), NAME varchar(256), EXAM_SEAT_NO varchar(256), MARK int)")

            except Exception as e:
                raise Exception(str(e) + "Error")

            cursor.execute(f"SELECT * FROM {className.lower()}")

            if dformat == "K4":
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[2]}','','{row[1]}','')")
                    connection.commit()
            else:
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[2]}','{row[1]}','','')")
                    connection.commit()
        
        # D3 FORMAT
        else:
            tableName = year + \
                request.session.get(f'{sec_key}_dept')+div + \
                queryData[0][1]+queryData[0][0]+dformat
            className = year+request.session.get(f'{sec_key}_dept')+div

            try:

                if dformat == "K5":
                    cursor.execute(
                        f"CREATE TABLE {tableName.lower()} (ROLL_NO varchar(3), ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), NAME varchar(256), UT1 int, UT2 int, AVG int, STUDENT_SIGN varchar(4))")
                else:
                    cursor.execute(
                        f"CREATE TABLE {tableName.lower()} (ROLL_NO varchar(3), NAME varchar(256), ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), UT1 int, UT2 int, UTAVG int, PROJECT1 int, PROJECT2 int, TOTAL int)")

            except Exception as e:
                raise Exception(str(e) + "Error at Line 754")

            cursor.execute(f"SELECT * FROM {className.lower()}")

            if dformat == "K5":
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[0]}','{row[2]}','','{row[1]}',0,0,0,'')")
                    connection.commit()
            else:
                for row in cursor.fetchall():
                    cursor.execute(
                        f"INSERT INTO {tableName.lower()} VALUES ('{row[0]}','{row[1]}','{row[2]}','',0,0,0,0,0,0)")
                    connection.commit()

        cursor.close()
        parms = {
            'username': request.session.get(f'{sec_key}_username'),
            'password': request.session.get(f'{sec_key}_password'),
            'dept': request.session.get(f'{sec_key}_dept'),
            'usertype': request.session.get(f'{sec_key}_usertype'),
            'registration': True,
            'formats': readJSON('acadx.json', 'marking_formats'),
            'division': readJSON('acadx.json', 'division'),
            'classes': readJSON('acadx.json', 'class'),
        }
        return render(request, 'SASM/REGISTER_SUBJECT.html', parms)
    except Exception as e:
        cursor.close()
        e = str(e)
        # code = e.split('|')[0]
        # msg = e.split('|')[1]
        code = e
        msg = e
        parms = {
            'code': e,
            'msg': msg
        }
        return render(request, 'SASM/SASMERROR.html', parms)


def SHEETSYNC(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    if request.session.get(f'{sec_key}_DFORMAT') == 'D3':
        postData = request.POST
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            request.session[f'{sec_key}_STUDENT_ROLLNO'] = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
            request.session[f'{sec_key}_STUDENT_ENROLLMENT'] = request.session.get(f'{sec_key}_STUDENT_ENROLLMENT')
            request.session[f'{sec_key}_STUDENT_FULLNAME'] = request.session.get(f'{sec_key}_STUDENT_FULLNAME')

            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + "D3"
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat
            try:
                cursor.execute(
                    f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '0'")
                queryData = cursor.fetchall()
            except Exception as e:
                raise Exception(
                    f"SASM_ERROR : 02 | The subject format ({request.session.get(f'{sec_key}_DFORMAT')}) provided is not registered. Please kindly register your subject before proceeding.")

            totalPracticals = int(queryData[0][1])
            request.session[f'{sec_key}_TOTAL_PRACTICAL_COUNT'] = totalPracticals
            maxMarks = queryData[0][2]
            minMarks = queryData[0][3]

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{request.session.get(f'{sec_key}_STUDENT_ROLLNO')}'")
            stdData = cursor.fetchall()[0]
            stdMarks = stdData[4:len(stdData)-2]
            if request.session.get(f'{sec_key}_DFORMAT') == 'K3':
                last2Fields = list(stdData[len(stdData)-3:])
            else:
                last2Fields = list(stdData[len(stdData)-2:])

            number_list = [i for i in range(1, totalPracticals+1)]
            sendData = zip(stdMarks, number_list)

            # TABLE DATA SENDING FROM HERE WITH DATABASE CONNECTION

            TB_Course = request.session.get(f'{sec_key}_SASM_SUBJECT')
            TB_CourseCode = request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')
            TB_Faculty = request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY')
            TB_Semester = request.session.get(f'{sec_key}_SEM')
            TB_NumberOfPracticals = len(number_list)
            TB_NumberList = number_list
            if request.session.get(f'{sec_key}_DFORMAT') == "K3":
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 7
            else:
                TB_ToatalColSpan = int(
                    request.session.get(f'{sec_key}_TOTAL_PRACTICAL_COUNT')) + 6

            cursor.execute(
                f"SELECT * FROM {subjectformat.lower()} WHERE ROLL_NO <> '0'")
            TB_StudentData = cursor.fetchall()
            request.session[f'{sec_key}_STUDENT_DATA'] = TB_StudentData

            # TABLE DATA SENDING END

            cursor.close()
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'DFORMAT': request.session.get(f'{sec_key}_DFORMAT'),
                     'formcontrol': 'F1F2F3',
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                     'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                     'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                     'subject': subjectName,
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'totalPracticals': totalPracticals,
                     'maxMarks': maxMarks,
                     'minMarks': minMarks,
                     'stdMarks': stdMarks,
                     'sendData': sendData,
                     'last2Fields': last2Fields,
                     'TB_Course': TB_Course,
                     'TB_CourseCode': TB_CourseCode,
                     'TB_Faculty': TB_Faculty,
                     'TB_Semester': textSemester(TB_Semester),
                     'TB_NumberOfPracticals': TB_NumberOfPracticals,
                     'TB_NumberList': TB_NumberList,
                     'TB_ToatalColSpan': TB_ToatalColSpan,
                     'TB_StudentData': TB_StudentData,
                     'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                     'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                     }
            return render(request, 'SASM/SHEETSYNC.html', parms)
        except Exception as e:
            e = str(e)
            code = e
            parms = {
                'code': e,
                'msg': msg
            }
            cursor.close()
            return render(request, 'SASM/SASMERROR.html', parms)

    elif request.method == 'POST' and request.session.get(f'{sec_key}_DFORMAT') == 'D5':
        postData = request.POST
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get(f'{sec_key}_database').lower(),
            )
            cursor = connection.cursor()
            request.session[f'{sec_key}_STUDENT_ROLLNO'] = postData['F2ROLLNO']
            request.session[f'{sec_key}_STUDENT_ENROLLMENT'] = postData['F2ENROLLMENT']
            request.session[f'{sec_key}_STUDENT_FULLNAME'] = postData['F2FULLNAME']

            subjectName = request.session.get(f'{sec_key}_SASM_SUBJECT_FULLNAME') + " - " + request.session.get(f'{sec_key}_SASM_SUBJECT') + f"({request.session.get(f'{sec_key}_SASM_SUBJECT_CODE')})"

            subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
            request.session[f'{sec_key}_SUBJECT_FORMAT'] = subjectformat
            try:
                roll = request.session.get(f'{sec_key}_STUDENT_ROLLNO')
                cursor.execute(
                    f"SELECT * FROM {subjectformat.lower()} where ROLL_NO = '{roll}'")
                queryData = cursor.fetchall()
            except Exception as e:
                raise Exception(
                    f"SASM_ERROR : 02 | The subject format ({request.session.get(f'{sec_key}_DFORMAT')}) provided is not registered. Please kindly register your subject before proceeding.")
            utandMicroMarks = []
            for i in range(4, 10):
                utandMicroMarks.append(queryData[0][i])

            # TABLE DATA START
                cursor.execute(f"SELECT * FROM {subjectformat.lower()}")
                tableData = cursor.fetchall()
            # TABLE DATA END

            cursor.close()
            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                     'dept': request.session.get(f'{sec_key}_dept'),
                     'usertype': request.session.get(f'{sec_key}_usertype'),
                     'err': "NO",
                     'formcontrol': 'D5F1F2F3',
                     'studentList': json.dumps(request.session.get(f'{sec_key}_STUDENT_LIST')),
                     'rollno': request.session.get(f'{sec_key}_STUDENT_ROLLNO'),
                     'enroll': request.session.get(f'{sec_key}_STUDENT_ENROLLMENT'),
                     'fullname': request.session.get(f'{sec_key}_STUDENT_FULLNAME'),
                     'subject': subjectName,
                     'faculty': request.session.get(f'{sec_key}_SASM_SUBJECT_FACULTY'),
                     'utmax': "20" if request.session.get(f'{sec_key}_DFORMAT') == 'D5' else "30",
                     'utandMicroMarks': utandMicroMarks,
                     'tableData': tableData,
                     'IN_CODE': readJSON('acadx.json', 'IN_CODE'),
                     'IN_NAME': readJSON('acadx.json', 'IN_NAME'),
                     }
            return render(request, 'SASM/SASMD3.html', parms)
        except Exception as e:
            e = str(e)
            code = e
            parms = {
                'code': code,
                'msg': "msg"
            }
            cursor.close()
            return render(request, 'SASM/SASMERROR.html', parms)
    else:
        e = "SASM_ERROR : 05 | An internal server error occurred at endpoint 'SELECT_STUDENT'. Please contact your administrator for assistance or try refreshing the page."
        code = e.split('|')[0]
        msg = e.split('|')[1]
        parms = {
            'code': code,
            'msg': msg
        }
        return render(request, 'SASM/SASMERROR.html', parms)


def UPDATESHEETSYNC(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    cnt = 0
    for i in request.POST:
        if str(i) != "csrfmiddlewaretoken":
            i = str(i)
            i = i.split('|')
            cnt += 1
            if cnt == 4:
                break

    e = "SASM_ERROR : TESTING 111 | DEVLOPING THIS MODULE."
    code = e.split('|')[0]
    msg = e.split('|')[1]
    parms = {
        'code': code,
        'msg': msg
    }
    return render(request, 'SASM/SASMERROR.html', parms)


def UPDATEFORMATBYEXCEL(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    try:
        raw_body = request.body.decode('utf-8')
        data = json.loads(raw_body)
        subjectformat = request.session.get(f'{sec_key}_SELECTEDCLASS') + request.session.get(f'{sec_key}_SASM_SUBJECT') + request.session.get(f'{sec_key}_SASM_SUBJECT_CODE') + request.session.get(f'{sec_key}_DFORMAT')
        processed_data = data
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database=request.session.get(f'{sec_key}_database').lower(),
        )
        cursor = connection.cursor()

        qr = f"DELETE FROM {subjectformat.lower()} WHERE ROLL_NO <> 0"
        cursor.execute(qr)
        for roll in range(1, len(data)):
            stringPatch = ""
            print(data[str(roll)].values())
            for i in data[str(roll)].values():
                if i == '__EMPTY':
                    i = ''
                stringPatch += f"'{i}',"
            print(stringPatch)
            finalQuery = f"INSERT INTO {subjectformat.lower()} VALUES({stringPatch[:-1]})"
            print(finalQuery)
            cursor.execute(finalQuery)

        cursor.close()
        connection.commit()
        return JsonResponse({'status': True, 'data': f"{subjectformat} is Updated Successfully!"})
    except Exception as e:
        return JsonResponse({'status': False, 'data': f"{subjectformat} is Not Matching Columns!"})


    sec_key = request.COOKIES.get('acadx_sec_key')

def SHOW_REGISTERED_SUBJECT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database=request.session.get(f'{sec_key}_database').lower(),
        )
        cursor = connection.cursor()

        # Getting Faculty name
        username = request.session.get(f'{sec_key}_username')
        cursor.execute(f"SELECT SUBJECT_FACULTY,SUBJECT_NAME,SUBJECT_CODE FROM centralsubject WHERE USERNAME = '{username}'")
        b = cursor.fetchall()
        print(b)
        fac_name = b[0][0]

        all_subjects = []
        for sub in b:
            all_subjects.append(sub[1]+sub[2])
        print(all_subjects)
        avilable_format = []
        for subject in all_subjects:
            print(subject)
            query = f"""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = '{request.session.get(f'{sec_key}_database').lower()}' 
                AND table_name LIKE '%{subject.lower()}%'
                """
            print(query)
            cursor.execute(query)
            tbnames = cursor.fetchall()
            print(tbnames)
            if len(tbnames) > 0:
                for tbname in tbnames:
                    avilable_format.append(tbname[0])

        FINAL_SUBJECT_LIST = []
        FINAL_SUBJECT_LIST_DATA = []
        for formats in avilable_format:
            FINAL_SUBJECT_LIST.append(formats.upper())
            
            single_subject = []
            class_name = formats[:4]
            division = formats[4]
            format_of = formats[-2:]
            if format_of == 'oc':
                format_of = "D-NOC"
                sub = formats[5:-4]
                subject_abb= sub[:3]
                subject_code= sub[3:]
            else:
                sub = formats[5:-2]
                subject_abb= sub[:3]
                subject_code= sub[3:]

            single_subject.append(class_name.upper())
            single_subject.append(division.upper())
            single_subject.append(f"{subject_abb}-{subject_code}".upper())
            single_subject.append(format_of.upper())
            FINAL_SUBJECT_LIST_DATA.append(single_subject)
        print(FINAL_SUBJECT_LIST_DATA, FINAL_SUBJECT_LIST)
        data = zip(FINAL_SUBJECT_LIST,FINAL_SUBJECT_LIST_DATA)
        parms = {
            'username': username,
            'table_data': data,
        }
        return render(request, 'SASM/DELETE_REGESTRATION.html',parms)
    except Exception as e:
        pass

def DELETE_SUBJECT_FORMAT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    data = json.loads(request.body)
    tbname = data.get('tbname')
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database=request.session.get(f'{sec_key}_database').lower(),
        )
        cursor = connection.cursor()
        cursor.execute(f"DROP TABLE IF EXISTS {tbname.lower()}")
        return JsonResponse({'status':True})
    except:
        return JsonResponse({'status':False})

