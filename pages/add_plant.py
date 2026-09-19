import streamlit as st
from datetime import time
from plant_manager import create_plant


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


# ---------------- PAGE HEADER ----------------

st.title("🌱 Add New Plant")

st.write(
    "Add a plant to your collection and create a personalized care schedule."
)

st.divider()


# ---------------- PLANT FORM ----------------

with st.form("add_plant_form"):

    st.subheader("🌿 Plant Information")

    col1, col2 = st.columns(2)

    with col1:

        plant_name = st.text_input(
            "Plant Name",
            placeholder="Example: Money Plant"
        )

    with col2:

        species = st.text_input(
            "Species",
            placeholder="Example: Epipremnum aureum"
        )

    location = st.selectbox(
        "📍 Plant Location",
        [
            "Indoor",
            "Balcony",
            "Garden",
            "Terrace",
            "Window",
            "Other"
        ]
    )

    st.divider()

    st.subheader("💧 Care Schedule")

    col1, col2 = st.columns(2)

    with col1:

        watering_days = st.number_input(
            "💧 Watering Interval (days)",
            min_value=0,
            max_value=60,
            value=7
        )

    with col2:

        fertilizer_days = st.number_input(
            "🌱 Fertilizing Interval (days)",
            min_value=0,
            max_value=180,
            value=30
        )

    reminder_time = st.time_input(
        "⏰ Daily Reminder Time",
        value=time(8, 0),
        step=900,
        format="12h"
    )

    st.caption(
        "Choose the time when you would like to receive plant-care reminders."
    )

    st.divider()

    submitted = st.form_submit_button(
        "🌱 Add Plant",
        use_container_width=True
    )


# ---------------- SAVE PLANT ----------------

if submitted:

    if not plant_name.strip():

        st.warning(
            "Please enter a plant name."
        )

    else:

        reminder_time_string = reminder_time.strftime("%H:%M")

        create_plant(
            st.session_state.user_id,
            plant_name.strip(),
            species.strip(),
            location,
            watering_days,
            fertilizer_days,
            reminder_time_string
        )

        st.success(
            f"🌿 {plant_name} has been added successfully!"
        )

        st.info(
            "You can view and manage this plant from My Plants."
        )