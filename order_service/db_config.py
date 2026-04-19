import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="8919524086@Ab",   
        database="order_db"
    )