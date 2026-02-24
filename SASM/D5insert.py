import pymysql,os
try:
    connection = pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
        database='erp_core',
    )
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM SYCWA")
    for row in cursor.fetchall():
        print(row[1])
        cursor.execute(f"INSERT INTO SYCW4ANOC VALUES ('{row[0]}','{row[2]}','{row[1]}','','','','','','1001')")
        connection.commit()
    cursor.close()
except Exception as e:
    print(e)