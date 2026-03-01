import sqlite3

# Підключеня до бази даних
connection = sqlite3.connect("university.db")
cursor = connection.cursor()

# Створення Таблць

    # Табиця з студентами
cursor.execute("""CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    age INTEGER,
                    major TEXT
               )""")

    # Табиця з курсами
cursor.execute("""CREATE TABLE IF NOT EXISTS courses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    courses_name TEXT,
                    teacher TEXT
               )""")
