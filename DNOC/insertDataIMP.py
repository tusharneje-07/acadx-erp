import runQuery as db

check,data = db.runQuery("SELECT * FROM TYCWA")

for row in data:
    print(row[0])
    a,b = db.runQuery(f"INSERT INTO tycw6anoc VALUES ('{row[0]}','{row[2]}','{row[1]}','','','','','','','1000')")
