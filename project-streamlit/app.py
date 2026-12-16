"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

st.title("🎓 Student Marks Calculator")

st.write("Enter student details below")

name = st.text_input("Student Name")
roll = st.text_input("Register Number")

st.subheader("Subject Marks")

m1 = st.number_input("Tamil", min_value=0, max_value=100)
m2 = st.number_input("English", min_value=0, max_value=100)
m3 = st.number_input("Maths", min_value=0, max_value=100)
m4 = st.number_input("Physics", min_value=0, max_value=100)
m5 = st.number_input("Python", min_value=0, max_value=100)

if st.button("Submit Marks"):

    marks = [m1, m2, m3, m4, m5]

    total = sum(marks)
    average = total / 5

    st.success("Marks Submitted Successfully!")

    st.write("Student Name:", name)
    st.write("Register Number:", roll)
    st.write("Total Marks:", total)
    st.write("Average:", round(average, 2))

    st.subheader("Mark Details")

    st.table({
        "Subject": ["Tamil", "English", "Maths", "Physics", "Python"],
        "Marks": marks
    })

    if all(mark >= 35 for mark in marks):
        st.success("Result: PASS")
    else:
        st.error("Result: FAIL")