import mysql.connector

def get_server_connection():
    return mysql.connector.connect(
        host="localhost",
        user="riya",
        password="123"
    )

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="riya",
        password="123",
        database="bankdb",
        autocommit=False
    )
