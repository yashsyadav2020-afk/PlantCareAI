import streamlit as st

from plant_manager import (
    get_settings,
    update_settings
)


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


# ---------------- PAGE HEADER ----------------

st.title("⚙️ Settings")

st.write(
    "Manage your account information and "
    "plant-care reminder preferences."
)

st.divider()


# ---------------- GET USER SETTINGS ----------------

user = get_settings(
    st.session_state.user_id
)

if user is None:
    st.error(
        "Unable to load your account information."
    )
    st.stop()


# ---------------- ACCOUNT INFORMATION ----------------

st.subheader("👤 Account Information")

with st.container(border=True):

    st.write(
        "Update the name associated with your PlantCare AI account."
    )

    with st.form("settings_form"):

        name = st.text_input(
            "Full Name",
            value=user["name"],
            placeholder="Enter your full name"
        )

        st.text_input(
            "📧 Email Address",
            value=user["email"],
            disabled=True
        )

        st.caption(
            "Email address cannot be changed from Settings."
        )

        st.divider()

        # ---------------- REMINDER SETTINGS ----------------

        st.subheader("🔔 Plant-Care Reminders")

        reminders = st.toggle(
            "Enable Plant Care Reminders",
            value=bool(user["reminders_enabled"])
        )

        if reminders:
            st.caption(
                "You will see plant-care reminders when "
                "your plants are due for watering or fertilizing."
            )
        else:
            st.caption(
                "Plant-care reminders are currently disabled."
            )

        st.divider()

        submitted = st.form_submit_button(
            "💾 Save Settings",
            use_container_width=True
        )


# ---------------- SAVE SETTINGS ----------------

if submitted:

    if not name.strip():

        st.warning(
            "⚠️ Name cannot be empty."
        )

    else:

        update_settings(
            st.session_state.user_id,
            name.strip(),
            reminders
        )

        st.session_state.user_name = name.strip()

        st.success(
            "✅ Settings saved successfully!"
        )