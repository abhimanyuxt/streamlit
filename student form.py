import streamlit as st 
import pandas as pd 
import os

CSV_FILE = "student_data.csv"

st.title("Student Form")

with st.form("Student Registration Form"):
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, max_value=100)
    email = st.text_input("Email")
    phone = st.number_input("Phone Number", min_value=1000000000, max_value=9999999999)
    branch = st.selectbox("Branch", ["Computer Science", "Electrical", "Mechanical", "Civil"])
    submitted = st.form_submit_button("Submit")

if submitted:
    if not name or not email or not phone:
        st.error("Please fill in all the required fields.")
    else:
       
        new_data = pd.DataFrame([{
            "Name": name,
            "Age": age,
            "Email": email,
            "Phone": phone,
            "Branch": branch
        }])
        
        # 2. Check if the CSV file already exists to decide whether to write column headers
        file_exists = os.path.exists(CSV_FILE)
        
        # 3. Append the new row to the CSV file (creates the file if it doesn't exist yet)
        new_data.to_csv(CSV_FILE, mode="a", header=not file_exists, index=False)

        st.success("Registration successful!")
        st.write("Name:", name)
        st.write("Email:", email)
        st.write("Age:", age)
        st.write("Phone Number:", phone)