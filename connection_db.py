################################################################################################
# This program contains methods for connection and disconnecting from the database.
# Date: 7/4/2026
################################################################################################
import mysql.connector
from mysql.connector import Error

connection = None

# This method connects the program to the database. This program returns the database connection object and the
# database cursor.
# Pre-Conditions:  None
# Post-Conditions: connection - database connection
#                  cursor     - database cursor
# Author: Michael Ely
# Date: 7/4/2026
def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",  # server ip address
            user="root",  # user
            password="password",  # user password
            database="gamedb"  # database name
        )

        if connection.is_connected():
            print("Successfully connected to the database!")

            cursor = connection.cursor()

            cursor.execute("SELECT VERSION();")
            db_version = cursor.fetchone()
            print(f"MySQL Server Version: {db_version[0]}")
            return connection, cursor
        else:
            return None, None

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None, None

# This method disconnects the program from the database.
# Pre-Conditions:  None
# Post-Conditions: None
# Author: Michael Ely
# Date: 7/4/2026
def disconnect_database():
    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")
