import mysql.connector


def get_connection():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Srihari_2004",   
        database="university_db"
    )

    return conn
