import pandas as pd

def calculate_gpa(student_data):
    if len(student_data) == 0:
        return 0
    return student_data['grade'].mean()

def get_attendance_rate(df):
    if len(df) == 0:
        return 0
    return df['attended'].mean() * 100