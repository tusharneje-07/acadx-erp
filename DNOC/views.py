from django.shortcuts import render,redirect
import pymysql
import os
# from . import runQuery as db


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
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
    'dept': request.session.get(f'{sec_key}_dept'),
    'usertype': request.session.get(f'{sec_key}_usertype'),
    'err': "NO",
    'FORMCONTROL': 'F1'
    }
    return render(request, 'DNOC/DNOC.html', parms)

def CLASS_SELECTED(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    subjectCodeOver = ""
    postData = request.POST
    try:
        subjectCodeOver = postData['SUBJECT_CODE']
    except:
        pass
    try:
        # FOR HOD
        if subjectCodeOver == "" and request.session.get(f'{sec_key}_usertype') == "HOD": 
            year = postData['YEAR']
            sem = postData['SEM']
            div = postData['DIV']
            subjectCode = postData['SUBJECT_CODE']
            username = request.session.get(f'{sec_key}_username')

            request.session[f'{sec_key}_DNOCYEAR'] = year
            request.session[f'{sec_key}_DNOCSEM'] = sem
            request.session[f'{sec_key}_DNOCDIV'] = div
            
            tableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
            

            check,sentTableData = db.runQuery(f"SELECT * FROM {tableName.lower()}")
            if not check:
                errStr = year+request.session.get(f'{sec_key}_dept')+sem+div
                raise Exception(f'Contcat Your HOD NOC for {errStr} is not created Yet.')


            facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
            check,output = db.runQuery(f"SELECT SUBJECT_NAME FROM {facultyTableName.lower()}")
            
            subjectHeaders = []
            for i in output:
                my_string = '-'.join(i)
                subjectHeaders.append(my_string)
                
            tableHeaders = ["Roll No","Enrollment No","Student Name"]
            tableHeaders = tableHeaders + subjectHeaders + ["Status"]
            
            a,b = db.runQuery(f"SELECT ROLL_NO,MASTER_STATUS FROM {tableName.lower()}")

            parms = {
                'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                'dept': request.session.get(f'{sec_key}_dept'),
                'usertype': request.session.get(f'{sec_key}_usertype'),
                'err': "NO",
                'FORMCONTROL': 'F1F2',
                'HODVIEW' : True,
                'class' : tableName[:len(tableName)-3],
                'sentTableData': sentTableData,
                'tableHeaders' : tableHeaders,
                'rolllist': b,
                'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),
            }
            return render(request, 'DNOC/DNOC.html', parms)
        
        # FOR LA
        elif request.session.get(f'{sec_key}_usertype') == "LA":
            year = postData['YEAR']
            sem = postData['SEM']
            div = postData['DIV']
            request.session[f'{sec_key}_DNOCYEAR'] = year
            request.session[f'{sec_key}_DNOCSEM'] = sem
            request.session[f'{sec_key}_DNOCDIV'] = div
            tableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
            check,sentTableData = db.runQuery(f"SELECT ROLL_NO,ENROLLMENT_NO,STUDENT_NAME,MASTER_STATUS FROM {tableName.lower()} WHERE MASTER_STATUS = '1002'")
            check,takenData = db.runQuery(f"SELECT ROLL_NO,ENROLLMENT_NO,STUDENT_NAME,MASTER_STATUS FROM {tableName.lower()} WHERE MASTER_STATUS = '1003'")
            if not check:
                raise Exception(f"Class {tableName[:len(tableName)-3]} is not Registered for DNOC.")
            parms = {
                'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                'dept': request.session.get(f'{sec_key}_dept'),
                'usertype': request.session.get(f'{sec_key}_usertype'),
                'err': "NO",
                'FORMCONTROL': 'F1F2',
                'class' : tableName[:len(tableName)-3],
                'sentTableData' : sentTableData,
                'takenData' : takenData,
                'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),


            }
            return render(request, 'DNOC/DNOC.html', parms)
        
        # FPR FA
        else:
            year = postData['YEAR']
            request.session[f'{sec_key}_DNOCYEAR'] = year
            sem = postData['SEM']
            request.session[f'{sec_key}_DNOCSEM'] = sem
            div = postData['DIV']
            request.session[f'{sec_key}_DNOCDIV'] = div
            subjectCode = postData['SUBJECT_CODE']
            request.session[f'{sec_key}_DNOCSUBJECTCODE'] = subjectCode
            username = request.session.get(f'{sec_key}_username')

            new_string = ''.join(username.split())
            username = new_string

            className = year+request.session.get(f'{sec_key}_dept')+div
            facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
            

            a,b = db.runQuery(f"SELECT * FROM centralsubject where SUBJECT_CODE = '{subjectCode}' and USERNAME = '{username}'")
            if not a:
                raise Exception("Subject D-NOC Format is Not Registered Yet!")
            if len(b) == 0:
                raise Exception(f"DNOC : 01 | Subject {subjectCode} is not registered under the username {request.session.get(f'{sec_key}_username')}.")
            c,d = db.runQuery(f"SELECT * FROM {facultyTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
            if a and c:
                dnoctableName = year+request.session.get(f'{sec_key}_dept')+div+b[0][1]+b[0][0]+'dnoc'
                check,output = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '100'")
                sentTableData = output
                SENDsubjectCode = d[0][0]
                SENDsubjectName = d[0][1]
                SENDsubjectFullName = d[0][2]
                SENDsubjectFaculty = d[0][3]
                check,SENDgetBackStudentList = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '101'")
            else:
                raise Exception(f"Subject {subjectCode} is not Registered on Username {username}.")
            

            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
            'dept': request.session.get(f'{sec_key}_dept'),
            'usertype': request.session.get(f'{sec_key}_usertype'),
            'err': "NO",
            'FORMCONTROL': 'F1F2',
            'sentData' : sentTableData,
            'titleLable' : ['ROLLNO','EXAMSEATNO','ENROLLMENT',"NAME",'LM','MP','SATUS'],
            'SENDsubjectCode' : SENDsubjectCode,
            'SENDsubjectName' : SENDsubjectName,
            'SENDsubjectFullName' : SENDsubjectFullName,
            'SENDsubjectFaculty' : SENDsubjectFaculty,
            'SENDgetBackStudentList' : SENDgetBackStudentList,
                'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),


            }
            return render(request, 'DNOC/DNOC.html', parms)
    except Exception as e:
        data = str(e).split(" ")
        if data[-1] == 'iterable':
            e = "Subject D-NOC Registration is not Done Yet!"
        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "YES",
        'code' : e
        }
        return render(request, 'DNOC/DNCOERROR.html', parms)

def GRANTHALLTKT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))

    postData = request.POST
    try:
        year = request.session[f'{sec_key}_DNOCYEAR']
        sem = request.session[f'{sec_key}_DNOCSEM']
        div = request.session[f'{sec_key}_DNOCDIV']
        tableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
        check,sentTableData = db.runQuery(f"SELECT ROLL_NO,ENROLLMENT_NO,STUDENT_NAME,MASTER_STATUS FROM {tableName.lower()} WHERE MASTER_STATUS = '1002'")
        check,takenData = db.runQuery(f"SELECT ROLL_NO,ENROLLMENT_NO,STUDENT_NAME,MASTER_STATUS FROM {tableName.lower()} WHERE MASTER_STATUS = '1003'")
        if not check:
            raise Exception(f"Class {tableName[:len(tableName)-3]} is not Registered for DNOC.")

        enroll = postData['enroll']
        check,op = db.runQuery(f"UPDATE {tableName.lower()} SET MASTER_STATUS = '1003' WHERE ENROLLMENT_NO = '{enroll}'")
        parms = {
            'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
            'dept': request.session.get(f'{sec_key}_dept'),
            'usertype': request.session.get(f'{sec_key}_usertype'),
            'err': "NO",
            'FORMCONTROL': 'F1F2',
            'class' : tableName[:len(tableName)-3],
            'sentTableData' : sentTableData,
            'takenData' :takenData,
            'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),

        }
        return render(request, 'DNOC/DNOC.html', parms)
    except Exception as e:
        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "YES",
        'code' : e
        }
        return render(request, 'DNOC/DNCOERROR.html', parms)

def UPDATESTATUSFA(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    postData = request.POST
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    
    try:
        if request.session.get(f'{sec_key}_DNOCSUBJECTCODE') == "" and request.session.get(f'{sec_key}_usertype') == "HOD": 
            year = postData['YEAR']
            sem = postData['SEM']
            div = postData['DIV']
            subjectCode = postData['SUBJECT_CODE']
            username = request.session.get(f'{sec_key}_username')
            new_string = ''.join(username.split())
            username = new_string
            request.session[f'{sec_key}_DNOCYEAR'] = year
            request.session[f'{sec_key}_DNOCSEM'] = sem
            request.session[f'{sec_key}_DNOCDIV'] = div
            
            tableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
            check,sentTableData = db.runQuery(f"SELECT * FROM {tableName.lower()}")
            if not check:
                errStr = year+request.session.get(f'{sec_key}_dept')+sem+div
                raise Exception(f'Contcat Your HOD NOC for {errStr} is not created Yet.')


            facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
            check,output = db.runQuery(f"SELECT SUBJECT_NAME FROM {facultyTableName.lower()}")
            
            subjectHeaders = []
            for i in output:
                my_string = '-'.join(i)
                subjectHeaders.append(my_string)
                
            tableHeaders = ["Roll No","Enrollment No","Student Name"]
            tableHeaders = tableHeaders + subjectHeaders + ["Status"]
            

            
            
            parms = {
                'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                'dept': request.session.get(f'{sec_key}_dept'),
                'usertype': request.session.get(f'{sec_key}_usertype'),
                'err': "NO",
                'FORMCONTROL': 'F1F2',
                'HODVIEW' : True,
                'class' : tableName[:len(tableName)-3],
                'sentTableData': sentTableData,
                'tableHeaders' : tableHeaders,
                'rolllist' : b,
                'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),
            }



            return render(request, 'DNOC/DNOC.html', parms)
        else:
            year = request.session.get(f'{sec_key}_DNOCYEAR')
            sem = request.session.get(f'{sec_key}_DNOCSEM')
            div = request.session.get(f'{sec_key}_DNOCDIV')
            subjectCode = request.session.get(f'{sec_key}_DNOCSUBJECTCODE')
            username = request.session.get(f'{sec_key}_username')
            new_string = ''.join(username.split())
            username = new_string
            className = year+request.session.get(f'{sec_key}_dept')+div
            facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
            
            a,b = db.runQuery(f"SELECT * FROM centralsubject where SUBJECT_CODE = '{subjectCode}' and USERNAME = '{username}'")
            c,d = db.runQuery(f"SELECT * FROM {facultyTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
            if a and c:
                dnoctableName = year+request.session.get(f'{sec_key}_dept')+div+b[0][1]+b[0][0]+'dnoc'
                check,output = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '100'")
                sentTableData = output
                SENDsubjectCode = d[0][0]
                SENDsubjectName = d[0][1]
                SENDsubjectFullName = d[0][2]
                SENDsubjectFaculty = d[0][3]
            else:
                raise Exception(f"Subject {subjectCode} is not Registered on Username {username}.")
            

            # Sample dictionary
            my_dict = postData
            matching_keys = []
            keys_of_interest = ['LM0', 'LM1', 'MP0', 'MP1']
            for key in my_dict:
                if key in keys_of_interest:
                    matching_keys.append(key)

            
            enroll = str(postData['enroll'])
            if len(matching_keys) > 0:
                if 'LM0' in matching_keys:
                    check,op = db.runQuery(f"UPDATE `{dnoctableName.lower()}` SET `LAB_MANUAL`='LM1' WHERE `ENROLLMENT_NO`='{enroll}'")
                    check,op = db.runQuery(f"SELECT SUBJECT_NAME from `{facultyTableName.lower()}`")
                    my_string = ','.join(sub_tuple[0] for sub_tuple in op)
                    centralTableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
                    check,op = db.runQuery(f"SELECT {my_string} FROM `{centralTableName.lower()}` WHERE ENROLLMENT_NO = '{enroll}'")
                    for row in op:
                        totalSubject = len(row)
                        sumofData = 0
                        for i in row:
                            sumofData += int(i)
                        if totalSubject == sumofData:
                            check,op = db.runQuery(f"UPDATE `{centralTableName.lower()}` SET `MASTER_STATUS`='1001' WHERE ENROLLMENT_NO = '{enroll}'")
                if 'LM1' in matching_keys:
                    pass
                if 'MP0' in matching_keys:
                    check,op = db.runQuery(f"UPDATE `{dnoctableName.lower()}` SET `MICRO_PROJECT`='MP1' WHERE `ENROLLMENT_NO`='{enroll}'")
                    check,op = db.runQuery(f"SELECT SUBJECT_NAME from `{facultyTableName.lower()}`")
                    my_string = ','.join(sub_tuple[0] for sub_tuple in op)
                    centralTableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
                    check,op = db.runQuery(f"SELECT {my_string} FROM `{centralTableName.lower()}` WHERE ENROLLMENT_NO = '{enroll}'")
                    for row in op:
                        totalSubject = len(row)
                        sumofData = 0
                        for i in row:
                            sumofData += int(i)
                        if totalSubject == sumofData:
                            check,op = db.runQuery(f"UPDATE `{centralTableName.lower()}` SET `MASTER_STATUS`='1001' WHERE ENROLLMENT_NO = '{enroll}'")
                if 'MP1' in matching_keys:
                    pass

                
            check,op = db.runQuery(f"SELECT LAB_MANUAL, MICRO_PROJECT FROM {dnoctableName.lower()} WHERE `ENROLLMENT_NO`='{enroll}'")

            if op[0][0] == 'LM1' and op[0][1] == 'MP1' and "ASSINGMENT" in postData:
                centralTableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
                clmname = SENDsubjectName
                check,op = db.runQuery(f"UPDATE `{dnoctableName.lower()}` SET `STATUS`='101' WHERE `ENROLLMENT_NO`='{enroll}'")
                a,b = db.runQuery(f"UPDATE {centralTableName.lower()} SET `{clmname}`= 1 WHERE ENROLLMENT_NO = '{enroll}'")
                check,op = db.runQuery(f"SELECT SUBJECT_NAME from `{facultyTableName.lower()}`")
                my_string = ','.join(sub_tuple[0] for sub_tuple in op)
                centralTableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
                check,op = db.runQuery(f"SELECT {my_string} FROM `{centralTableName.lower()}` WHERE ENROLLMENT_NO = '{enroll}'")
                for row in op:
                    totalSubject = len(row)
                    sumofData = 0
                    
                    for i in row:
                        sumofData += int(i)

                    

                    if totalSubject == sumofData:
                        check,op = db.runQuery(f"UPDATE `{centralTableName.lower()}` SET `MASTER_STATUS`='1001' WHERE ENROLLMENT_NO = '{enroll}'")


            a,b = db.runQuery(f"SELECT * FROM centralsubject where SUBJECT_CODE = '{subjectCode}' and USERNAME = '{username}'")
            c,d = db.runQuery(f"SELECT * FROM {facultyTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
            if a and c:
                dnoctableName = year+request.session.get(f'{sec_key}_dept')+div+b[0][1]+b[0][0]+'dnoc'
                check,output = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '100'")
                sentTableData = output
                SENDsubjectCode = d[0][0]
                SENDsubjectName = d[0][1]
                SENDsubjectFullName = d[0][2]
                SENDsubjectFaculty = d[0][3]
                check,SENDgetBackStudentList = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '101'")
            else:
                raise Exception(f"Subject {subjectCode} is not Registered on Username {username}.")

            parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
            'dept': request.session.get(f'{sec_key}_dept'),
            'usertype': request.session.get(f'{sec_key}_usertype'),
            'err': "NO",
            'FORMCONTROL': 'F1F2',
            'sentData' : sentTableData,
            'SENDsubjectCode' : SENDsubjectCode,
            'SENDsubjectName' : SENDsubjectName,
            'SENDsubjectFullName' : SENDsubjectFullName,
            'SENDsubjectFaculty' : SENDsubjectFaculty,
        'SENDgetBackStudentList' : SENDgetBackStudentList,
        'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),
            }
            return render(request, 'DNOC/DNOC.html', parms)
    except Exception as e:
        if str(e) == "'ProgrammingError' object is not iterable":
            e = "Please Contact HOD to Make Central NOC for Selected Class."
        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "YES",
        'code' : e
        }
        return render(request, 'DNOC/DNCOERROR.html', parms)

def ALLOWHALLTKT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    postData = request.POST
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    try:
        if request.session.get(f'{sec_key}_usertype') == "HOD":
            year = request.session[f'{sec_key}_DNOCYEAR']
            sem = request.session[f'{sec_key}_DNOCSEM']
            div = request.session[f'{sec_key}_DNOCDIV']
            
            tableName = year+request.session.get(f'{sec_key}_dept')+sem+div+'noc'
            check,sentTableData = db.runQuery(f"SELECT * FROM {tableName.lower()}")
            enroll = postData['enroll']
            
            if not check:
                errStr = year+request.session.get(f'{sec_key}_dept')+sem+div
                raise Exception(f'Contcat Your HOD NOC for {errStr} is not created Yet.')
                
            i,j = db.runQuery(f"UPDATE `{tableName.lower()}` SET `MASTER_STATUS`='1002' WHERE ENROLLMENT_NO = '{enroll}'")
            facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
            check,output = db.runQuery(f"SELECT SUBJECT_NAME FROM {facultyTableName.lower()}")
            
            subjectHeaders = []
            for i in output:
                my_string = '-'.join(i)
                subjectHeaders.append(my_string)
                
            tableHeaders = ["Roll No","Enrollment No","Student Name"]
            tableHeaders = tableHeaders + subjectHeaders + ["Status"]
            a,b = db.runQuery(f"SELECT ROLL_NO,MASTER_STATUS FROM {tableName.lower()}")
            check,sentTableData = db.runQuery(f"SELECT * FROM {tableName.lower()}")

            parms = {
                'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
                'dept': request.session.get(f'{sec_key}_dept'),
                'usertype': request.session.get(f'{sec_key}_usertype'),
                'err': "NO",
                'FORMCONTROL': 'F1F2',
                'HODVIEW' : True,
                'class' : tableName[:len(tableName)-3],
                'sentTableData': sentTableData,
                'tableHeaders' : tableHeaders,
                'rolllist': b,
                'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),
            }
            return render(request, 'DNOC/DNOC.html', parms)
    except Exception as e:
        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "YES",
        'code' : e
        }
        return render(request, 'DNOC/DNCOERROR.html', parms)

def GETBACKSTUDENT(request):
    sec_key = request.COOKIES.get('acadx_sec_key')
    
    if not request.session.get(f'{sec_key}_authstatus'):
        return redirect('/AUTH')
    db = DatabaseOperations(request.session.get(f'{sec_key}_database'))
    try:
        subjectCode = request.session[f'{sec_key}_DNOCSUBJECTCODE']
        year = request.session[f'{sec_key}_DNOCYEAR']
        sem = request.session[f'{sec_key}_DNOCSEM']
        div = request.session[f'{sec_key}_DNOCDIV']

        username = request.session.get(f'{sec_key}_username')
        enroll = request.POST['enroll']
        

        facultyTableName = 'fa'+request.session.get(f'{sec_key}_dept')+sem+div
        a,b = db.runQuery(f"SELECT * FROM centralsubject where SUBJECT_CODE = '{subjectCode}' and USERNAME = '{username}'")
        if len(b) == 0:
            raise Exception(f"DNOC : 01 | Subject {subjectCode} is not registered under the username {request.session.get(f'{sec_key}_username')}.")
        c,d = db.runQuery(f"SELECT * FROM {facultyTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")


        tableName = request.session[f'{sec_key}_DNOCYEAR']+request.session.get(f'{sec_key}_dept')+ request.session[f'{sec_key}_DNOCDIV'] + b[0][1] + subjectCode + 'dnoc'

        a,b = db.runQuery(f"UPDATE {tableName.lower()} SET STATUS = '100', LAB_MANUAL = 'LM0', MICRO_PROJECT = 'MP0' WHERE ENROLLMENT_NO = '{enroll}'")

        check,SENDgetBackStudentList = db.runQuery(f"SELECT * FROM {tableName.lower()} where status = '101'")



        a,b = db.runQuery(f"SELECT * FROM centralsubject where SUBJECT_CODE = '{subjectCode}' and USERNAME = '{username}'")
        if len(b) == 0:
            raise Exception(f"DNOC : 01 | Subject {subjectCode} is not registered under the username {request.session.get(f'{sec_key}_username')}.")
        c,d = db.runQuery(f"SELECT * FROM {facultyTableName.lower()} WHERE SUBJECT_CODE = '{subjectCode}'")
        if a and c:
            dnoctableName = year+request.session.get(f'{sec_key}_dept')+div+b[0][1]+b[0][0]+'dnoc'
            check,output = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '100'")
            sentTableData = output
            SENDsubjectCode = d[0][0]
            SENDsubjectName = d[0][1]
            SENDsubjectFullName = d[0][2]
            SENDsubjectFaculty = d[0][3]
            check,SENDgetBackStudentList = db.runQuery(f"SELECT * FROM {dnoctableName.lower()} where status = '101'")
        else:
            raise Exception(f"Subject {subjectCode} is not Registered on Username {username}.")
        

        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "NO",
        'FORMCONTROL': 'F1F2',
        'sentData' : sentTableData,
        'titleLable' : ['ROLLNO','EXAMSEATNO','ENROLLMENT',"NAME",'LM','MP','SATUS'],
        'SENDsubjectCode' : SENDsubjectCode,
        'SENDsubjectName' : SENDsubjectName,
        'SENDsubjectFullName' : SENDsubjectFullName,
        'SENDsubjectFaculty' : SENDsubjectFaculty,
        'SENDgetBackStudentList' : SENDgetBackStudentList,
        'YEAR' : request.session.get(f'{sec_key}_DNOCYEAR'),
                'DIV' : request.session.get(f'{sec_key}_DNOCDIV'),

        }
        return render(request, 'DNOC/DNOC.html', parms)

        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
            'dept': request.session.get(f'{sec_key}_dept'),
            'usertype': request.session.get(f'{sec_key}_usertype'),
            'err': "YES",
            'code' : "No ERROR",
            'SENDgetBackStudentList' : SENDgetBackStudentList,
            }
        return render(request, 'DNOC/DNOC.html', parms)
    except Exception as e:
        parms = {'username': request.session.get(f'{sec_key}_username'), 'password': request.session.get(f'{sec_key}_password'),
        'dept': request.session.get(f'{sec_key}_dept'),
        'usertype': request.session.get(f'{sec_key}_usertype'),
        'err': "YES",
        'code' : e
        }
        return render(request, 'DNOC/DNCOERROR.html', parms)
    