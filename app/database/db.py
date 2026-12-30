
import sqlite3

DB_NAME = "student_support.db"


def create_database():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            student_id TEXT PRIMARY KEY,
            student_name TEXT,
            course_name TEXT,
            payment_status TEXT
        )
    """)

    cursor.executemany("""
        INSERT OR IGNORE INTO payments
        (student_id, student_name, course_name, payment_status)
        VALUES (?, ?, ?, ?)
    """, [
        ("STU001", "Rahul", "Python", "Paid"),
        ("STU002", "Priya", "Java", "Pending"),
        ("STU003", "Amit", "Data Science", "Failed")
    ])

    connection.commit()
    connection.close()


def get_payment_details(student_id):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT student_name, course_name, payment_status
        FROM payments
        WHERE student_id = ?
    """, (student_id,))

    result = cursor.fetchone()

    connection.close()

    return result
