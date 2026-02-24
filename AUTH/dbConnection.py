import pymysql,os
try:
    connection = pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
        database='erp_core'
    )

    cursor = connection.cursor()
except Exception as e:
    print(e)