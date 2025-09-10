import pymysql

connection = pymysql.connect(
    host='localhost',
    user='root',        # or python_user
    password='Chrispine',  # or StrongPass123
)

cursor = connection.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS chris")
print("All Done!")
