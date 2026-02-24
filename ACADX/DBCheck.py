import MySQLdb

def check_mysql_connection(host, user, password, database):
    try:
        # Attempt to connect to the MySQL server
        connection = MySQLdb.connect(
            host=host,
            user=user,
            password=password,
            db=database
        )
        
        # If the connection is successful, print a success message
        print("Connection to MySQL successful!")
        
        # Close the connection
        connection.close()
    except MySQLdb.Error as e:
        # If there is an error, print the error message
        print(f"Error connecting to MySQL: {e}")

# Replace these values with your own database credentials
host = "localhost"
user = "root"
password = ""
database = "erp_core"

# Call the function to check the MySQL connection
check_mysql_connection(host, user, password, database)
