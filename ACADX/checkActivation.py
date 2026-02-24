import pymysql
SUCCESS_STATUS = False

def runQuery(query):
    try:
        connection = pymysql.connect(
            host='bkzcfkoohjy13qamogvr-mysql.services.clever-cloud.com',
            user='uwkpzzq6ncfburhd',
            password='ICWelWMIsLudgdTimkEW',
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
    check,op = runQuery(f"SELECT `client-id`,`client-name`,`client-activation-status`,`clilent-ip`,`AUTHENTICATOR`,`VERSION`,`LICENSE`,`VALIDTY`,`DEPT` FROM `acadx-package-client` WHERE `client-id` = '{id}'")
    return op[0]


def matchActivationStatus(activationString):
    check,op = runQuery(f"SELECT * FROM `acadx-package-client` WHERE `ACTIVATION_STRING` = '{activationString}'")
    if check and len(op) > 0:
        return True,op[0]
    else:
        return False,[]

def fillClientInfo(a,b):
    check,op = runQuery(f"UPDATE `acadx-package-client` SET `AUTHENTICATOR` = '{a}', `client-activation-status` = '1' WHERE `client-id` = '{b[0]}'")

def updateClientIp(ip,id):
    check,op = runQuery(f"UPDATE `acadx-package-client` SET `clilent-ip` = '{ip}'WHERE `client-id` = '{id}'")