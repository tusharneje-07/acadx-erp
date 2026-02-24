from django.shortcuts import render, redirect
from django.http import HttpResponse
from . import dbConnection as DB
import pymysql
import calendar
import datetime
from datetime import date
import os
import json
from django.conf import settings
import traceback
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import io
import requests
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import textwrap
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

def index_SAMS(request):
    if request.session.get('authstatus'):
        try:
            connection = pymysql.connect(
                host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
                database=request.session.get('database'),
            )
            
            cursor = connection.cursor()
            cursor.execute(f"SELECT STUDENT_UID FROM `amscore` WHERE CRT_DATE = '{date.today()}' AND AMS_STATUS = '0'")
            
            finalList = []
            enroll = set(cursor.fetchall())
            for num in enroll:
                finalList.append(num[0][4:])
            
            syDefaulters = []
            tyDefaulters = []
            cursor.execute(f"SELECT ENROLLMENT FROM sy{request.session.get('dept')}a")
            for en in cursor.fetchall():
                for i in finalList:
                    if en[0] == i:
                        syDefaulters.append(en[0])

            cursor.execute(f"SELECT ENROLLMENT FROM ty{request.session.get('dept')}a")
            for en in cursor.fetchall():
                for i in finalList:
                    if en[0] == i:
                        tyDefaulters.append(en[0])

            
            cursor.execute(f"SELECT COUNT(*) FROM sy{request.session.get('dept')}a")
            
            sytotal = int(cursor.fetchall()[0][0])


            cursor.execute(f"SELECT COUNT(*) FROM ty{request.session.get('dept')}a")
            tytotal = int(cursor.fetchall()[0][0])

            sylen = len(syDefaulters)
            tylen = len(tyDefaulters)

            syrem = sytotal - sylen
            tyrem = tytotal - tylen

            parms = {'username': request.session.get('username'), 'password': request.session.get('password'),
                     'dept': request.session.get('dept'),
                     'usertype': request.session.get('usertype'),
                     'sylen' : sylen,
                     'tylen' : tylen,
                     'sytotal' : sytotal,
                     'tytotal' : tytotal,
                     'syrem' : syrem,
                     'tyrem' : tyrem,

                     }
            connection.close()
            return render(request, 'SAMS/SAMS_index.html', parms)
        except Exception as e:
            print(e)
            return render(request, 'SAMS/error_01.html')
    else:
        return redirect('/AUTH')


def filterdata(request):
    os.system('cls')
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database=request.session.get('database'),
        )

        cursor = connection.cursor()
    except Exception as e:
        pass
    if not request.session.get('authstatus'):
        connection.close()
        return redirect('/AUTH')
    if request.GET.get('filter_select') == 'F1':
        enrollment = request.GET.get('F1_enrollment')
        month = request.GET.get('F1_month')
        try:
            if enrollment=="":
                raise Exception("Provide Valid Enrollment Number.")
            if month == "till_now":
                sendmonth = "Overall"
                cursor.execute(
                    f"Select count(*) from amscore where STUDENT_UID like '%{enrollment}%' and AMS_STATUS = 1")
                rows = cursor.fetchall()
                total_present = rows

                cursor.execute(
                    f"Select count(*) from amscore where STUDENT_UID like '%{enrollment}%'")
                rows = cursor.fetchall()
                total_marks = rows

            else:
                sendmonth = calendar.month_name[int(month)]
                cursor.execute(
                    f"Select count(*) from amscore where STUDENT_UID like '%{enrollment}%' AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%' and AMS_STATUS = 1")
                rows = cursor.fetchall()
                total_present = rows

                cursor.execute(
                    f"Select count(*) from amscore where STUDENT_UID like '%{enrollment}%' AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
                rows = cursor.fetchall()
                total_marks = rows

            if int(total_marks[0][0]) == 0:
                raise Exception(
                    f"No Records found for month {calendar.month_name[int(month)]}.")
            cursor.execute(
                f"Select FULL_NAME from amscore where STUDENT_UID like '%{enrollment}%' AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
            rows = cursor.fetchall()
            fullname = rows[0][0]
            fullname = fullname.split(' ')[1].capitalize(
            ) + ' ' + fullname.split(' ')[0].capitalize()

            # Graph 2 Data [TH/Practical Percentage]
            cursor.execute(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enrollment}%' AND AMS_TYPE = 'TH' AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
            TH_total = cursor.fetchall()
            TH_total = TH_total[0][0]

            cursor.execute(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enrollment}%' AND AMS_TYPE = 'TH' AND AMS_STATUS = 1 AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
            TH_present = cursor.fetchall()
            TH_present = TH_present[0][0]

            cursor.execute(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enrollment}%' AND AMS_TYPE = 'PR' AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
            PR_total = cursor.fetchall()
            PR_total = PR_total[0][0]

            cursor.execute(
                f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{enrollment}%' AND AMS_TYPE = 'PR' AND AMS_STATUS = 1 AND CRT_DATE like '%{datetime.datetime.now().year}-{month}-%'")
            PR_present = cursor.fetchall()
            PR_present = PR_present[0][0]

            if TH_total == 0:
                TH_total = 1
                TH_present = 1
            if PR_total == 0:
                PR_total = 1
                PR_present = 1

            TH_persentage = float("{:.2f}".format(
                float((TH_present/TH_total)*100)))
            PR_persentage = float("{:.2f}".format(
                float((PR_present/PR_total)*100)))
            TH_PR_Avg = float((TH_persentage + PR_persentage)/2)
            remainper = 100 - TH_PR_Avg
            connection.close()
            parms = {'data': rows,
                     'absent': total_present,
                     'total': total_marks,
                     'per': "{:.2f}".format(TH_PR_Avg),
                     'remainper': remainper,
                     'enrollment': enrollment,
                     'month': sendmonth,
                     'filter': "F1",
                     'stdname': fullname,
                     'TH_total': TH_total,
                     'TH_present': TH_present,
                     'PR_total': PR_total,
                     'PR_present': PR_present,
                     'TH_persentage': TH_persentage,
                     'PR_persentage': PR_persentage,
                     'TH_PR_Avg': TH_PR_Avg,
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'),
                     }
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)
        except Exception as e:
            parms = {'err': 'NO',
                     'msg': e,
                     'filter': "F1",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'), }
            connection.close()
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)

    elif request.GET.get('filter_select') == 'F4':
        limit = readJSON("acadx.json","LOW_ATT_PER")
        try:
            if request.GET.get('F4_month') == 'till_now':
                cursor.execute("Select * from amscore")
            else:
                cursor.execute(
                    f"Select * from amscore where crt_date like '%{datetime.datetime.now().year}-{request.GET.get('F4_month')}-%'")

            rows = cursor.fetchall()
            if len(rows) == 0:
                raise Exception(
                    f"No Records found for month {calendar.month_name[int(request.GET.get('F4_month'))]}.")
            enroll_lessthan70 = set()
            name_lessthan70 = set()
            lessthan70 = set()
            for row in rows:
                enroll = (row[0])[4:]
                if request.GET.get('F4_month') == 'till_now':
                    cursor.execute(
                        f"Select count(*), full_name from amscore where STUDENT_UID like '%{enroll}%'")
                else:
                    cursor.execute(
                        f"Select count(*), full_name from amscore where STUDENT_UID like '%{enroll}%' and crt_date like '%{datetime.datetime.now().year}-{request.GET.get('F4_month')}-%'")
                getData = cursor.fetchall()
                total_mark = int((getData)[0][0])
                name = getData[0][1]

                if request.GET.get('F4_month') == 'till_now':
                    cursor.execute(
                        f"Select count(*), full_name from amscore where STUDENT_UID like '%{enroll}%' and ams_status = 1")
                else:
                    cursor.execute(
                        f"Select count(*), full_name from amscore where STUDENT_UID like '%{enroll}%' and ams_status = 1 and crt_date like '%{datetime.datetime.now().year}-{request.GET.get('F4_month')}-%'")
                getData = cursor.fetchall()
                total_present = int((getData)[0][0])

                percentage = float((total_present / total_mark)*100)
                percentage = float("{:.2f}".format(percentage))

                if percentage < limit:
                    lessthan70.add(enroll + " | " + name +
                                   " | " + str(percentage))
                    enroll_lessthan70.add(enroll)
                    name_lessthan70.add(name)

            lessthan70arr = sorted(lessthan70)
            final_enroll = []
            final_names = []
            final_percentage = []
            final_total_student = []
            for i in lessthan70arr:
                final_enroll.append(i.split(" | ")[0])
                final_names.append(i.split(" | ")[1])
                final_percentage.append(i.split(" | ")[2])

            for i in range(len(final_names)):
                final_total_student.append(i)

            sentData = zip(final_enroll, final_names, final_percentage)


            classSepration = []
            classSepration.append(final_enroll)
            classSepration.append(final_names)
            classSepration.append(final_percentage)




            classes = set()
            for i in final_enroll:
                classname = i[-5:]
                classes.add(classname)

            all_Data = []
            std_counts = []
            for class_name in classes:
                fappend = []
                for cnt in range(len(final_enroll)):
                    if final_enroll[cnt][-5:] ==  class_name:
                        data = []
                        
                        cursor.execute(f"SELECT ROLL_NO FROM {class_name} WHERE ENROLLMENT = {final_enroll[cnt][:-5]}")
                        data.append(cursor.fetchall()[0][0])
                        data.append(final_enroll[cnt][:-5])
                        data.append(final_names[cnt])
                        data.append(str(final_percentage[cnt]) + " %")

                        fappend.append(data) 

                ls = []
                ls.append(f"{class_name[:-1]} & Division - {class_name[-1]}" )
                ls.append(fappend)

                genData = []
                genData.append(class_name)
                cursor.execute(f"SELECT COUNT(*) FROM {class_name}")
                std_class_count = cursor.fetchall()[0][0]
                genData.append(std_class_count)
                std_low = len(fappend)
                genData.append(std_low)
                per = "{:.2f}".format((std_low/std_class_count)*100)
                performance = 100.00-float(per)
                genData.append(str(performance) + " %")


                std_counts.append(genData)
                all_Data.append(ls)


            connection.close()
            request.session['low_att_std'] = all_Data
            request.session['limit'] = limit
            request.session['low_classes'] = list(classes)
            parms = {
                'filter': "F4",
                'final_total_student': final_total_student,
                'final_enroll': final_enroll,
                'final_names': final_names,
                'final_percentage': final_percentage,
                'sentData': sentData,
                'username': request.session.get('username'),
                'usertype': request.session.get('usertype'),
                'dept': request.session.get('dept'),
                'new_data' : all_Data,
                'limit': limit,
                'classes' : list(classes),
                'general_table' : std_counts,
                'notice_heading' : readJSON("acadx.json","LOW_NOTICE_HEADING")
            }
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)
        except Exception as e:
            connection.close()
            parms = {'err': 'NO',
                     'msg': e,
                     'filter': "F1",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'), }
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)

    elif request.GET.get('filter_select') == 'F2':
        try:
            longError = False
            # PRODUCTION CHANGE ::: add Division in classname
            classname = request.GET.get('F2_class')+request.session.get('dept')+request.GET.get('F2_division')
            startDate = request.GET.get('F2_fromdate')
            endDate = request.GET.get('F2_todate')
            semester = request.GET.get('F2_semester')
            division = request.GET.get('F2_division')
            
            if startDate == "" or endDate == "":
                raise Exception("Select and Enter Propper Data")


            subjectTable = 'fa'+request.session.get('dept')+semester+division
            try:
                cursor.execute(f'SELECT * FROM {subjectTable}')
            except Exception as e:
                raise Exception(f"This Service for class {classname}-SEM({semester})-DIV({division}) is not available!")
            rows = cursor.fetchall()
            subjectCodes = [i[0] for i in rows]
            subjectName = [i[1] for i in rows]
            subjectcount = len(subjectName)
            
            classCount = 0;
            cursor.execute(f"SELECT COUNT(*) FROM {classname}")
            classCount = int(cursor.fetchall()[0][0])
            total_taken_TH = []
            total_taken_PR = []
            total_taken = []

            total_attended_TH = []
            total_attended_PR = []
            for sub in subjectName:
                # cursor.execute(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT='{sub}' AND CRT_DATE >= '2023-font_size_cont-31' AND CRT_DATE <= '2024-01-01' AND BATCH LIKE '%{division}%' AND AMS_TYPE = 'TH'")
                cursor.execute(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT='{sub}' AND CRT_DATE >= '{startDate}' AND CRT_DATE <= '{endDate}' AND BATCH LIKE '%{division}%' AND AMS_TYPE = 'TH' AND STUDENT_UID LIKE '%{classname}'")
                total_taken_TH.append(int(cursor.fetchall()[0][0])//classCount)

                # cursor.execute(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT='{sub}' AND CRT_DATE >= '2023-font_size_cont-31' AND CRT_DATE <= '2024-01-01' AND BATCH LIKE '%{division}%' AND AMS_TYPE = 'PR'")
                cursor.execute(f"SELECT COUNT(*) FROM AMSCORE WHERE SUBJECT='{sub}' AND CRT_DATE >= '{startDate}' AND CRT_DATE <= '{endDate}' AND BATCH LIKE '%{division}%' AND AMS_TYPE = 'PR' AND STUDENT_UID LIKE '%{classname}'")
                total_taken_PR.append(int(cursor.fetchall()[0][0])//classCount)


                


            for i in range(len(total_taken_TH)):
                total_taken.append(total_taken_TH[i] + total_taken_PR[i])
                
            student_data_send = []
            cursor.execute(f'SELECT * FROM {classname}')
            overallClassPerformance = 0
            noLectureFlag = 0
            for i in cursor.fetchall():
                stddata = []
                stddata.append(i[0])
                stddata.append(i[1])

                totalper = 0
                for sub,totaltaken in zip(subjectName,total_taken):
                    avgper = 0
                    cursor.execute(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{i[2]}%' AND SUBJECT = '{sub}' AND AMS_TYPE = 'TH' AND AMS_STATUS = 1 AND CRT_DATE >= '{startDate}' AND CRT_DATE <= '{endDate}'")
                    attendedLecture = int(cursor.fetchall()[0][0])

                    cursor.execute(f"SELECT COUNT(*) FROM amscore WHERE STUDENT_UID LIKE '%{i[2]}%' AND SUBJECT = '{sub}' AND AMS_TYPE = 'PR' AND AMS_STATUS = 1 AND CRT_DATE >= '{startDate}' AND CRT_DATE <= '{endDate}'")
                    attendedPractical = int(cursor.fetchall()[0][0])

                    stddata.append(attendedLecture)
                    stddata.append(attendedPractical)
                    stddata.append(attendedLecture+attendedPractical)
                    allSubjectsStr = ''.join(subjectName)
                    if attendedLecture == attendedPractical == totaltaken == 0:
                        if totaltaken == 0:
                            noLectureFlag += 1
                            stdper = 0.0
                        attendedLecture, attendedPractical, totaltaken = 1,1,1
                    else:
                        stdper = ((attendedLecture+attendedPractical)/totaltaken)*100
                        if stdper > 100.0:
                            stdper = 100.0
                    
                    totalper += stdper
                    stddata.append(round(stdper,2))

                overallClassPerformance += round(totalper/len(subjectName),2)
                stddata.append(round(totalper,2))
                stddata.append(round(totalper/len(subjectName),2))


                student_data_send.append(stddata)

            overallClassPerformance = overallClassPerformance/classCount

            sentalldata = zip(subjectName,subjectCodes,total_taken_TH,total_taken_PR,total_taken,student_data_send)
            totalheaderdata = zip(total_taken_TH,total_taken_PR,total_taken)


            parms = {'msg': f'Monthly Report for {classname} from date {startDate} to date {endDate}',
                     'filter': "F2",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'),
                     'sentalldata':sentalldata,
                     'totalsubjects':subjectName,
                     'totalheaderdata':totalheaderdata,
                     'stddata':student_data_send,
                     'overallClassPerformance':round(overallClassPerformance,2),
                     'classname':classname}
            connection.close()
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)
        except Exception as e:
            parms = {'err': 'NO',
                    #  'msg': f'Monthly Report for {classname} from date {startDate} to date {endDate} is not availabe!',
                    'msg' : e,
                     'filter': "F1",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'),
                     'longError' : longError }
            connection.close()
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)

    elif request.GET.get('filter_select') == 'F3':
        try:
            date = request.GET.get('F3_selectedDate')
            if date == "":
                raise Exception('Enter Propper Date!')
            
            cursor.execute(f"SELECT STUDENT_UID,FULL_NAME FROM AMSCORE WHERE CRT_DATE = '{date}' AND AMS_STATUS = 0 ORDER BY STUDENT_UID")
            data = sorted(set(cursor.fetchall()))

            defaulters_enroll = []
            defaulters_name = []
            defaulters_class = []
            for i in data:
                defaulters_enroll.append(i[0][4:-5])
                defaulters_class.append(i[0][-5:])
                defaulters_name.append(i[1])

            sentData = zip(defaulters_enroll, defaulters_name)
            defaulters_class = list(sorted(set(defaulters_class)))
            overll_data = []
            # Checking Class Wise Data
            for cl in list(defaulters_class):
                cursor.execute(f'SELECT * FROM {cl}')
                data = cursor.fetchall()
                class_data = []
                for i in data:
                    std_data = []
                    if str(i[2]) in defaulters_enroll:
                        std_data.append(i[0])
                        std_data.append(i[2])
                        std_data.append(i[1])
                        std_data.append(i[4])
                        contact_info = str(i[5]) + ', ' + str(i[6])
                        std_data.append(contact_info)
                        class_data.append(std_data)
                overll_data.append(class_data)

            sentData = zip(defaulters_class,overll_data)
            parms = {'err': 'NO',
                     'msg': f'Absent Students of Date : {date}',
                     'sentData': sentData,
                     'overll_data' : zip(defaulters_class,list(overll_data)),
                     'filter': "F3",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'),}
            connection.close()
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)
        except Exception as e:
            connection.close()
            parms = {'err': 'NO',
                     'msg': e,
                     'filter': "F1",
                     'username': request.session.get('username'),
                     'usertype': request.session.get('usertype'),
                     'dept': request.session.get('dept'),}
            return render(request, 'SAMS/SAMS_SubDashboard.html', parms)


def GENERATE_LETTERS(request):
    try:
        content = "Hello Guys!"
        names = ["Tushar","Akshada","Neha"]
        formData = request.GET
        data = request.session.get("low_att_std")
        for d in data:
            cl_name = str(d[0][:4])+str(d[0][-1])
            if d[0][:4]+d[0][-1] == str(formData.get("class_name")):
                std_data = d[1]
                break;
        
        # Generate the PDF with the welcome letters
        pdf_buffer = generate_welcome_letters("https://acadx.tusharneje.online/acadx-1.2.0/letterhead.png",formData,list(std_data))
        file_name = "Detain Letters_" + str(formData.get('class_name'))
        response = HttpResponse(pdf_buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{file_name}.pdf"'
        return response
    except Exception as e:
        print(e)
    pass

def generate_welcome_letters(image_url,formData,stdData):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    if formData.get('font_size') == '':
        font_size_cont = 12
    else:
        font_size_cont = int(formData.get('font_size'))
    # Define margins and footer space
    margin = 0.75 * inch
    footer_space = 1.0 * inch  # Space for the signature

    # Download and prepare the image
    image_buffer = download_image(image_url)
    image = ImageReader(image_buffer)
    pdfmetrics.registerFont(TTFont('TimesNewRoman', 'C:/times.ttf'))
    pdfmetrics.registerFont(TTFont('TimesNewRoman-Bold', 'C:/timesbd.ttf'))
    pdfmetrics.registerFont(TTFont('TimesNewRoman-Italic', 'C:/timesi.ttf'))
    pdfmetrics.registerFont(TTFont('TimesNewRoman-BoldItalic', 'C:/timesbi.ttf'))




    for i in range(0, len(stdData)):
        c.drawImage(image, margin, height - 3 * inch, width=width-(2*margin), height=None, preserveAspectRatio=True)
        
        # DATE
        current_date = datetime.datetime.now().strftime("%d/%m/%Y")
        c.setFont("TimesNewRoman", font_size_cont)
        c.drawRightString(width - margin, height - 2.4 * inch, f"Date - {current_date}")


        # Letter Title
        text = formData.get('letter_heading')
        c.setFont("TimesNewRoman-Bold", font_size_cont+2)
        text_width = c.stringWidth(text)
        center_x = margin
        center_y = height - 3.5 * inch
        c.drawCentredString(center_x + text_width / 2, center_y, text)
        
        name = stdData[i][2]
        name = name + " "*(30-len(name))
        roll = stdData[i][0]
        enroll = stdData[i][1]
        percentage = stdData[i][3]
        month = "MONTH HERE"

        if formData.get("class_name")[:2] == "FY":
            class_name = f"First Year ({formData.get('class_name')[-1]})"
        elif formData.get("class_name")[:2] == "SY":
            class_name = f"Second Year ({formData.get('class_name')[-1]})"
        elif formData.get("class_name")[:2] == "TY":
            class_name = f"Third Year ({formData.get('class_name')[-1]})"


        dept = formData.get("dept_name")
        cc_name = formData.get("cc_name")
        hod_name = formData.get("hod_name")

        # Letter Content
    
        content = str(formData.get("letter_content")).replace("##NAME",name).replace("##ROLL",str(roll)).replace("##ENROLL",str(enroll)).replace("##CLASS",class_name).replace("##DEPT",dept).replace("##HOD",hod_name).replace("##CC",cc_name).replace("##PER",percentage).replace("##MONTH",month)

        wrap_font = {
            12:"100",
            13:"93",
            14:"86",
            15:"79",
            16:"68",
        }

        content = wrap_text(content,int(wrap_font[font_size_cont]))

        c.setFont("TimesNewRoman", font_size_cont)
        text = c.beginText(margin, height - 4.2 * inch)
        text.setTextOrigin(margin, height - 4.2 * inch)
        for line in content.split('\n'):
            words = line.split()
            for word in words:
                if word.startswith('<b>') and word.endswith('</b>'):
                    c.setFont("Times-Bold", font_size_cont)
                    word = word[3:-4]
                elif word.startswith('<i>') and word.endswith('</i>'):
                    c.setFont("Times-Italic", font_size_cont)
                    word = word[3:-4]
                else:
                    c.setFont("Times-Roman", font_size_cont)
                
                text.textOut(word + ' ')
            text.textLine('')

        
        c.drawText(text)

        


        # Add HOD text at the bottom right
        hod_text = hod_name
        c.setFont("TimesNewRoman", font_size_cont)
        text_width = c.stringWidth(hod_text)
        
        # Calculate position for HOD text
        hod_x = width - margin - text_width
        hod_y = margin + footer_space + 50
        
        # Draw the HOD text
        c.drawString(margin+50, hod_y, cc_name)
        c.drawString(margin+50, hod_y+20, "Class Co-ordinator")

        c.drawString(hod_x-50, hod_y, hod_name)
        c.drawString(hod_x-50, hod_y+20, "Head of Department")


        if formData.get('water_mark') and not formData.get('computer_gen'):
            c.setFont("TimesNewRoman", 9)
            text = "Generated By Acadx!"
            text_width = c.stringWidth("Generated By Acadx!")
            center_x = (width - text_width) / 2
            center_y = height - 11.2 * inch
            c.drawCentredString(center_x + text_width / 2, center_y, text)

        if formData.get('computer_gen') and not formData.get('water_mark'):
            c.setFont("TimesNewRoman", 9)
            text = "This is a computer-generated letter. It is valid only if signed by the HOD or CC."
            text_width = c.stringWidth(text)
            center_x = (width - text_width) / 2
            center_y = height - 11.2 * inch
            c.drawCentredString(center_x + text_width / 2, center_y, text)

        if formData.get('computer_gen') and formData.get('water_mark'):
            c.setFont("TimesNewRoman", 9)
            text = "This is a computer-generated letter. It is valid only if signed by the HOD or CC. | Generated by Acadx!"
            text_width = c.stringWidth(text)
            center_x = (width - text_width) / 2
            center_y = height - 11.2 * inch
            c.drawCentredString(center_x + text_width / 2, center_y, text)

        
        c.showPage()
    
    c.save()
    buffer.seek(0)
    
    return buffer


def download_image(image_url):
    response = requests.get(image_url)
    response.raise_for_status()
    return io.BytesIO(response.content)


def wrap_text(text, line_length):
    lines = []
    current_line = ''
    
    words = text.split()
    in_bold = False
    in_italic = False
    
    for word in words:
        # Handle the #newl marker
        if '#newl' in word:
            parts = word.split('#newl')
            for i, part in enumerate(parts):
                if current_line and len(current_line + ' ' + part) > line_length:
                    lines.append(current_line)
                    current_line = part
                else:
                    current_line += ' ' + part if current_line else part
                
                if i < len(parts) - 1:
                    lines.append(current_line)
                    current_line = ''
        
        # Handle the #tab marker
        elif '#tab' in word:
            parts = word.split('#tab')
            for i, part in enumerate(parts):
                if current_line and len(current_line + ' ' + part) > line_length:
                    lines.append(current_line)
                    current_line = '    ' + part  # Add tab spaces to the next line
                else:
                    current_line += ' ' + part if current_line else part
                
                if i < len(parts) - 1:
                    lines.append(current_line)
                    current_line = '    '  # Start the next part with tab spaces
        
        # Handle the #sb and #eb markers for bold text
        elif '#sb' in word or '#eb' in word:
            parts = word.split('#sb' if '#sb' in word else '#eb')
            if '#sb' in word:
                in_bold = True
            else:
                in_bold = False

            for i, part in enumerate(parts):
                if current_line and len(current_line + ' ' + part) > line_length:
                    lines.append(current_line)
                    current_line = part if not in_bold else f'<b>{part}</b>'
                else:
                    current_line += ' ' + part if current_line else part if not in_bold else f'<b>{part}</b>'
                
                if i < len(parts) - 1:
                    lines.append(current_line)
                    current_line = ''
        
        # Handle the #si and #ei markers for italic text
        elif '#si' in word or '#ei' in word:
            parts = word.split('#si' if '#si' in word else '#ei')
            if '#si' in word:
                in_italic = True
            else:
                in_italic = False

            for i, part in enumerate(parts):
                if current_line and len(current_line + ' ' + part) > line_length:
                    lines.append(current_line)
                    current_line = part if not in_italic else f'<i>{part}</i>'
                else:
                    current_line += ' ' + part if current_line else part if not in_italic else f'<i>{part}</i>'
                
                if i < len(parts) - 1:
                    lines.append(current_line)
                    current_line = ''
        
        else:
            if len(current_line + ' ' + word) <= line_length:
                current_line += ' ' + word if current_line else word
            else:
                lines.append(current_line)
                current_line = word

    if current_line:
        lines.append(current_line)
    
    return '\n'.join(lines)

def create_text_box(c, text, x, y, width, height):
    wrapped_text = wrap_text(text, 88)  # Wrap the text with a limit of 88 characters
    text_object = c.beginText(x, y)
    text_object.setFont("Times-Roman", font_size_cont)
    text_object.setLeading(14)
    
    for line in wrapped_text.split('\n'):
        words = line.split()
        for word in words:
            if word.startswith('<b>') and word.endswith('</b>'):
                c.setFont("Times-Bold", font_size_cont)
                word = word[3:-4]
            elif word.startswith('<i>') and word.endswith('</i>'):
                c.setFont("Times-Italic", font_size_cont)
                word = word[3:-4]
            else:
                c.setFont("Times-Roman", font_size_cont)
                
            text_object.textOut(word + ' ')
        text_object.textLine('')

        if text_object.getY() < y - height:
            break

    c.drawText(text_object)

