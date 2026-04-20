import streamlit as st
import pandas as pd
import plotly.express as px
from database import init_db, add_student_record, get_all_records, search_student
from utils import calculate_gpa, get_attendance_rate

st.set_page_config(page_title="Мониторинг успеваемости", layout="wide")

init_db()

st.title("📊 Мониторинг успеваемости студентов")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["➕ Добавить данные", "📈 Дашборд", "🔍 Поиск студента"])

with tab1:
    st.header("Добавить запись студента")
    
    with st.form("add_record"):
        col1, col2 = st.columns(2)
        with col1:
            student_name = st.text_input("ФИО студента")
            student_group = st.text_input("Группа")
            grade = st.selectbox("Оценка", [2, 3, 4, 5], index=2)
        with col2:
            date = st.date_input("Дата", value=pd.Timestamp.now().date())
            subject = st.text_input("Предмет")
            attended = st.checkbox("Посещал")
        
        submitted = st.form_submit_button("Сохранить")
        
        if submitted and student_name and student_group:
            success = add_student_record(student_name, student_group, grade, subject, date, attended)
            if success:
                st.success("✅ Запись добавлена!")
                st.rerun()
            else:
                st.error("❌ Ошибка сохранения")

with tab2:
    st.header("Общая аналитика")
    
    records = get_all_records()
    if not records.empty:
        df = records
        
        col1, col2, col3 = st.columns(3)
        with col1:
            avg_gpa = df['grade'].mean()
            st.metric("Средний GPA", f"{avg_gpa:.2f}")
        with col2:
            attendance_rate = get_attendance_rate(df)
            st.metric("Посещаемость", f"{attendance_rate:.1f}%")
        with col3:
            total_students = df['student_name'].nunique()
            st.metric("Студентов", total_students)
        
        fig_grades = px.histogram(df, x='grade', title="Распределение оценок")
        st.plotly_chart(fig_grades, use_container_width=True)
        
        group_attendance = df.groupby('student_group')['attended'].mean().reset_index()
        fig_att = px.bar(group_attendance, x='student_group', y='attended', 
                        title="Посещаемость по группам")
        st.plotly_chart(fig_att, use_container_width=True)
    else:
        st.info("📝 Добавьте первые записи для анализа")

with tab3:
    st.header("Поиск студента")
    search_name = st.text_input("Введите ФИО студента")
    
    if search_name:
        student_data = search_student(search_name)
        if not student_data.empty:
            st.dataframe(student_data)
            gpa = calculate_gpa(student_data)
            st.success(f"🧑‍🎓 GPA студента: {gpa:.2f}")
        else:
            st.warning("Студент не найден")