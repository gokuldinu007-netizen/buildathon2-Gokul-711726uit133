import streamlit as st
st.write("HELLO")
st.title("💪 BMI Calculator")
st.write("Find out your Body Mass Index in seconds.")
name = st.text_input("Name")
col1, col2 = st.columns(2)
height_cm = col1.number_input("Height (cm)", min_value=100, max_value=250, value=170)
weight_kg = col2.number_input("Weight (kg)", min_value=20, max_value=200, value=65)

if st.button("Calculate BMI"):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    greeting = f"{name}, your" if name else "Your"
    st.metric(label=f"{greeting} BMI", value=f"{bmi:.1f}", delta=category)
