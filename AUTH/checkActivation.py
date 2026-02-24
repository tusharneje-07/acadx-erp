import pymysql
SUCCESS_STATUS = False

def runQuery(query):
    try:
        connection = pymysql.connect(
            host='bkzcfkoohjy13qamogvr-mysql.services.clever-cloud.com',
            user='uwkpzzq6ncfburhd',
            password='mr03nEa5h2JVmdaOE7Xp',
            database='bkzcfkoohjy13qamogvr',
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

def isActive(id):
    check,op = runQuery(f"SELECT `client-activation-status` FROM `acadx-package-client` WHERE `client-id` = '{id}'")
    if str(op[0][0]) == '1':
        return True
    else:
        return False

def getInfo(id):
    check,op = runQuery(f"SELECT * FROM `acadx-package-client` WHERE `client-id` = '{id}'")
    return op[0]