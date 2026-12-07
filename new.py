import streamlit as st 

st.title("Student Registration Form")

if "students" not in st.session_state:
     st.session_state.students = []

with st.form("student_form") :
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0)
    email = st.text_input("Email")
    branch = st.text_input("Branch")
    submit_button = st.form_submit_button("Submit")

if submit_button:
    if not name or not email or not branch:
        st.error("Please fill in all the required fields.")
    else:
        student_data = {
            "Name": name,
            "Age": age,
            "Email": email,
            "Branch": branch
        }
        st.session_state.students.append(student_data)
        st.success("Student registered successfully!")

st.subheader("Registered Students")

st.write("Total Students:", len(st.session_state.students))

st.dataframe(st.session_state.students)