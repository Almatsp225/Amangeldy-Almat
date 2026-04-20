import sqlite3
import pandas as pd
import os

DB_NAME = "students.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS student_records (
            id INTEGER PRIMARY KEY,
            student_name TEXT,
            student_group TEXT,
            grade INTEGER,
            subject TEXT,
            record_date TEXT,
            attended INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def add_student_record(name, group, grade, subject, date, attended):
    conn = sqlite3.connect(DB_NAME)
    conn.execute('''
        INSERT INTO student_records 
        (student_name, student_group, grade, subject, record_date, attended)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, group, grade, subject, str(date), int(attended)))
    conn.commit()
    conn.close()
    return True

def get_all_records():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM student_records", conn)
    conn.close()
    return df

def search_student(name):
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM student_records WHERE student_name LIKE ?", 
                          conn, params=(f'%{name}%',))
    conn.close()
    return df