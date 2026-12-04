import streamlit as st 
st.title("Student 360")
st.write("Student Lifestyle GPA predictor ")
study_hours = st.slider("Study Hours per day",0,12,0)
stress = st.selectbox("Stress level",["Low","Medium","High"])
sleep = st.slider("Sleep Hours per day",0,12,0)
screen_time = st.slider("Screen Time per day",0,12,0)

if study_hours > 5 and stress == "Low" and screen_time < 3 or sleep >= 8:
    cgpa = 8

elif study_hours > 5 and stress == "Medium" and screen_time < 5 or sleep >= 7:
    cgpa = 5.5

elif study_hours > 5 and stress == "High":
    cgpa = 5

elif study_hours < 3 and stress == "High" and screen_time > 9 or sleep < 5:
    cgpa = 3

elif screen_time >8 and stress == "High" and sleep < 5 and study_hours < 2:
    cgpa = 2

else:
    cgpa = 4

if st.button("Predict GPA"):
    st.success(f"Predicted CGPA: {cgpa}/10 " )