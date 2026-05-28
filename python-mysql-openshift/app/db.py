import os
import time
import mysql.connector
from mysql.connector import Error


DB_HOST = os.getenv("DB_HOST", "mysql")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")


def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


def init_db():
    retries = 10

    for attempt in range(retries):
        try:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255) NOT NULL
                )
            """)

            connection.commit()

            cursor.close()
            connection.close()

            print("Database initialized successfully")
            return

        except Error as error:
            print(f"Database not ready yet. Attempt {attempt + 1}/{retries}")
            print(error)
            time.sleep(3)

    raise Exception("Could not connect to database after retries")