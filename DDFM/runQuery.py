import pymysql,os
SUCCESS_STATUS = False

def isExecuted():
    return SUCCESS_STATUS
def runQuery(query):
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
            database='erp_core',
        )
        cursor = connection.cursor()
        cursor.execute(query)
        SUCCESS_STATUS = True
        return True,cursor.fetchall()
    except Exception as e:
        SUCCESS_STATUS = False
        print(e)
        return False,e
    finally:
        connection.commit()
        cursor.close()