import streamlit as st
from datetime import date
from db import create_db, insert_data, fetch_data, register_user, login_user

# Initialize DB
create_db()

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None

st.title("Intern Performance System")

# ---------------- LOGIN / REGISTER ----------------
if not st.session_state.logged_in:
    menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

    if menu == "Register":
        name = st.text_input("Name")
        office_id = st.text_input("Office ID")
        domain = st.text_input("Domain")
        role = st.text_input("Role")
        password = st.text_input("Password", type="password")

        if st.button("Register"):
            try:
                register_user(name.strip(), office_id.strip(), domain.strip(), role.strip(), password.strip())
                st.success("Registered successfully!")
            except:
                st.error("User already exists!")

    else:
        name = st.text_input("Name")
        office_id = st.text_input("Office ID")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user = login_user(office_id.strip())

            if user and user[0] == name.strip() and user[4] == password.strip():
                st.session_state.logged_in = True
                st.session_state.current_user = (name.strip(), office_id.strip())
                st.rerun()
            else:
                st.error("Invalid credentials!")

# ---------------- DASHBOARD ----------------
else:
    name, office_id = st.session_state.current_user

    st.success(f"Welcome {name}")

    attendance_date = st.date_input("Select Date", value=date.today())
    assigned = st.number_input("Tasks Assigned", min_value=0)
    completed = st.number_input("Tasks Completed", min_value=0)
    description = st.text_area("Task Description")

    if st.button("Submit"):
        if completed > assigned:
            st.error("Completed cannot exceed assigned!")
        else:
            insert_data(name, office_id, str(attendance_date), assigned, completed, description.strip())
            st.success("Data stored successfully!")

    st.subheader("Recent Entries")
    data = fetch_data()
    if data:
        st.dataframe(data)

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()