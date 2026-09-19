import streamlit as st
from datetime import datetime, date, timedelta
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")

from plant_manager import (
    get_user_plants,
    get_settings
)

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


st.title("🌱 PlantCare AI")

st.subheader(
    f"Welcome back, {st.session_state.user_name}! 👋"
)

st.write(
    "Keep your plants healthy, organized, and on schedule."
)


plants = get_user_plants(
    st.session_state.user_id
)

settings = get_settings(
    st.session_state.user_id
)


# =========================================================
# PLANT OVERVIEW
# =========================================================

total_plants = len(plants)

watering_today = 0
fertilizing_today = 0

now = datetime.now(IST)
today = now.date()


for plant in plants:

    reminder_time = datetime.strptime(
        plant["reminder_time"],
        "%H:%M"
    ).time()

    reminder_datetime = datetime.combine(
        today,
        reminder_time
    )


    # -------------------------
    # WATERING STATUS
    # -------------------------

    if plant["last_watered"] is None:

        # New plant has never been watered.
        # Once reminder time is reached, it is due.
        if now >= reminder_datetime:
            watering_today += 1

    else:

        last_watered = date.fromisoformat(
            plant["last_watered"]
        )

        if plant["watering_days"] == 0:

            next_water = (
                last_watered
                + timedelta(days=1)
            )

        else:

            next_water = (
                last_watered
                + timedelta(
                    days=plant["watering_days"]
                )
            )

        if (
            next_water <= today
            and now >= reminder_datetime
        ):
            watering_today += 1


    # -------------------------
    # FERTILIZER STATUS
    # -------------------------

    if plant["last_fertilized"] is None:

        # New plant has never been fertilized.
        # Once reminder time is reached, it is due.
        if now >= reminder_datetime:
            fertilizing_today += 1

    else:

        last_fertilized = date.fromisoformat(
            plant["last_fertilized"]
        )

        if plant["fertilizer_days"] == 0:

            next_fertilizer = (
                last_fertilized
                + timedelta(days=1)
            )

        else:

            next_fertilizer = (
                last_fertilized
                + timedelta(
                    days=plant["fertilizer_days"]
                )
            )

        if (
            next_fertilizer <= today
            and now >= reminder_datetime
        ):
            fertilizing_today += 1


# =========================================================
# OVERVIEW CARDS
# =========================================================

st.subheader("📊 Plant Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🌿 Total Plants",
        total_plants
    )

with col2:
    st.metric(
        "💧 Watering Due",
        watering_today
    )

with col3:
    st.metric(
        "🌱 Fertilizing Due",
        fertilizing_today
    )


st.divider()


# =========================================================
# LIVE REMINDERS
# =========================================================

st.subheader("🔔 Today's Plant Care")


@st.fragment(run_every="10s")
def show_reminders():

    current_plants = get_user_plants(
        st.session_state.user_id
    )

    current_settings = get_settings(
        st.session_state.user_id
    )

    now = datetime.now(IST)
    today = now.date()


    # -------------------------
    # REMINDERS DISABLED
    # -------------------------

    if not current_settings["reminders_enabled"]:

        st.info(
            "🔕 Plant-care reminders are currently disabled. "
            "You can enable them from Settings."
        )

        return


    reminders_found = False


    for plant in current_plants:

        reminder_time = datetime.strptime(
            plant["reminder_time"],
            "%H:%M"
        ).time()

        reminder_datetime = datetime.combine(
            today,
            reminder_time
        )


        # =================================================
        # WATERING REMINDER
        # =================================================

        if plant["last_watered"] is None:

            # Brand-new plant
            if now >= reminder_datetime:

                reminders_found = True

                st.warning(
                    f"💧 **{plant['name']}** needs watering "
                    f"⏰ at {plant['reminder_time']}"
                )

        else:

            last_watered = date.fromisoformat(
                plant["last_watered"]
            )

            if plant["watering_days"] == 0:

                next_water_date = (
                    last_watered
                    + timedelta(days=1)
                )

            else:

                next_water_date = (
                    last_watered
                    + timedelta(
                        days=plant["watering_days"]
                    )
                )


            if (
                next_water_date <= today
                and now >= reminder_datetime
            ):

                reminders_found = True

                st.warning(
                    f"💧 **{plant['name']}** needs watering "
                    f"⏰ at {plant['reminder_time']}"
                )


        # =================================================
        # FERTILIZER REMINDER
        # =================================================

        if plant["last_fertilized"] is None:

            # Brand-new plant
            if now >= reminder_datetime:

                reminders_found = True

                st.warning(
                    f"🌱 **{plant['name']}** needs fertilizing "
                    f"⏰ at {plant['reminder_time']}"
                )

        else:

            last_fertilized = date.fromisoformat(
                plant["last_fertilized"]
            )

            if plant["fertilizer_days"] == 0:

                next_fertilizer_date = (
                    last_fertilized
                    + timedelta(days=1)
                )

            else:

                next_fertilizer_date = (
                    last_fertilized
                    + timedelta(
                        days=plant["fertilizer_days"]
                    )
                )


            if (
                next_fertilizer_date <= today
                and now >= reminder_datetime
            ):

                reminders_found = True

                st.warning(
                    f"🌱 **{plant['name']}** needs fertilizing "
                    f"⏰ at {plant['reminder_time']}"
                )


    # =================================================
    # NO REMINDERS
    # =================================================

    if not reminders_found:

        st.success(
            "🎉 All caught up! "
            "No plant-care tasks are due right now."
        )


show_reminders()


st.divider()


# =========================================================
# YOUR PLANTS
# =========================================================

st.subheader("🌿 Your Plants")


if not plants:

    st.info(
        "You haven't added any plants yet. "
        "Go to **Add Plant** to get started."
    )

else:

    for plant in plants:

        with st.container(border=True):

            st.markdown(
                f"### 🌿 {plant['name']}"
            )

            col1, col2 = st.columns(2)


            with col1:

                st.write(
                    f"**Species:** "
                    f"{plant['species'] or 'Not specified'}"
                )

                st.write(
                    f"**Location:** "
                    f"{plant['location'] or 'Not specified'}"
                )


                if plant["watering_days"] == 0:

                    st.write(
                        "**💧 Watering:** Daily"
                    )

                else:

                    st.write(
                        f"**💧 Watering:** "
                        f"Every {plant['watering_days']} days"
                    )


            with col2:

                st.write(
                    f"**🌱 Fertilizing:** "
                    f"Every {plant['fertilizer_days']} days"
                )

                st.write(
                    f"**⏰ Reminder:** "
                    f"{plant['reminder_time']}"
                )


                if plant["last_watered"] is None:

                    st.write(
                        "**Last Watered:** Not done yet"
                    )

                else:

                    st.write(
                        f"**Last Watered:** "
                        f"{plant['last_watered']}"
                    )
