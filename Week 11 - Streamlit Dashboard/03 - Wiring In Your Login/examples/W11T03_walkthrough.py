# 03 - Wiring In Your Login/W11T03_walkthrough.ipynb

import streamlit as st
import bcrypt

# 1. `st.form()` — batch inputs, nothing reruns until submit
# Build a form with two inputs and a submit button, and show a success message using the values once submitted.

with st.form("information"):
    university = st.text_input("Enter your university:")
    course_name = st.text_input("Enter your course name:")
    enter = st.form_submit_button("Submit")

if enter:
    st.success(f"{course_name} from {university}.")

# 3. Storing the login result in `session_state`
# Explain, in one sentence, why `st.rerun()` is called immediately after setting `logged_in = True`.

# st.run() is called immefdiately after setting logged_in = True because we want to refresh the app to restart the script from the top and show the protected content after a login only.

# Topic 3 Challenge
# Combine a register form and a login form on one page. After a successful login, hide both forms and show a protected message using `st.stop()`.

if "users" not in st.session_state:
    st.session_state.users = {}     # username -> hashed password

def register(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True

def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("register_form"):
        new_username = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        submitted = st.form_submit_button("Register")

    if submitted:
        if register(new_username, new_password):
            st.success(f"Registered {new_username}.")
        else:
            st.error("That username is already taken.")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Incorrect login.")
else:
    st.success("You are logged in.")

if not st.session_state.logged_in:
    st.stop()

st.write("Shared dataset unlocked")
st.stop()