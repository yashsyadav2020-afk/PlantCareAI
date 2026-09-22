import streamlit as st
import re
from database import register_user, login_user


# ---------------- REGISTER ----------------

def show_register():
    st.subheader("Create Account")

    name = st.text_input("Full Name", key="register_name")
    email = st.text_input("Email", key="register_email")
    password = st.text_input(
        "Password",
        type="password",
        key="register_password"
    )

    if st.button("Create Account", use_container_width=True):

        name = name.strip()
        email = email.strip().lower()

        if not name or not email or not password:
            st.warning("Please fill in all fields.")
            return

        # Name validation
        if not all(
            part.isalpha()
            for part in name.split()
        ):
            st.warning(
                "Name should contain only letters and spaces."
            )
            return

        # Gmail validation
        if not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@gmail\.com",
            email
        ):
            st.warning(
                "Please enter a valid Gmail address."
            )
            return

        # Password validation
        if len(password) < 6:
            st.warning(
                "Password must contain at least 6 characters."
            )
            return

        result = register_user(
            name,
            email,
            password
        )

        if result == "success":
            st.success(
                "Account created successfully! You can now login."
            )

        elif result == "invalid_email":
            st.error(
                "Please enter a valid Gmail address."
            )

        elif result == "exists":
            st.error(
                "This email is already registered."
            )


# ---------------- LOGIN ----------------

def show_login():
    st.subheader("Welcome Back")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button(
        "Login",
        use_container_width=True
    ):

        if not email or not password:
            st.warning(
                "Please enter email and password."
            )
            return

        user = login_user(
            email.strip().lower(),
            password
        )

        if user:
            st.session_state.logged_in = True
            st.session_state.user_id = user["id"]
            st.session_state.user_name = user["name"]

            st.success(
                "Login successful!"
            )

            st.rerun()

        else:
            st.error(
                "Invalid email or password."
            )
