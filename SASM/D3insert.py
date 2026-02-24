import pymysql,os
try:
    connection = pymysql.connect(
        host=os.getenv('DB_HOST', 'localhost'),
                user=os.getenv('DB_USER', 'root'),
                password=os.getenv('DB_PASSWORD', ''),
        database='erp_core',
    )
    cursor = connection.cursor()
    # Input - 1> Subject Code,Name(short) 2> Class (Year,Sem,Div) 3> Min Marks 4> Max Marks 5> total number of practical 6> D format
    # cursor.execute("SELECT * FROM tycwa")
    # for row in cursor.fetchall():
    #     print(row[1])
    #     cursor.execute(f"INSERT INTO tycwapwp22616d3 VALUES ('{row[0]}','{row[2]}','','{row[1]}',0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)")
    #     connection.commit()
    # cursor.close()

    cursor.execute("CREATE TABLE THETABLEOFTR ( ROLL_NO varchar(3), ENROLLMENT_NO varchar(256), EXAM_SEAT_NO varchar(256), `1` int, `2` int, TOTAL int, `T.E_MAX` int)")
except Exception as e:
    print(e)