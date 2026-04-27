import mysql.connector
from mysql.connector import Error

def get_connection():

    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='smart_payroll',
            user='root',
            password='V@su1010'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"[!] Error while connecting to MySQL: {e}")
        return None