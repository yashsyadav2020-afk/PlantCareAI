import streamlit as st
from datetime import datetime

from plant_manager import (
    get_user_plants,
    water_user_plant,
    fertilize_user_plant,
    remove_plant,
    get_plant_history,
    update_plant_reminder
)

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()

st.title("🌿 My Plants")

st.write(
    f"Manage your plants, care schedule, and reminders, "
    f"{st.session_state.user_name}."
)

st.divider()

plants = get_user_plants(
    st.session_state.user_id
)

if not plants:
    st.info(
        "🌱 You haven't added any plants yet."
    )
    st.write(
        "Go to **Add Plant** to create your first plant."
    )
    st.stop()


st.subheader("📊 Your Plant Collection")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "🌿 Total Plants",
        len(plants)
    )

with col2:
    st.metric(
        "⏰ Active Reminders",
        len(plants)
    )


st.divider()


for plant in plants:

    with st.container(border=True):

        st.markdown(
            f"### 🌱 {plant['name']}"
        )

        if plant["species"]:
            st.caption(
                f"Species: {plant['species']}"
            )

        st.divider()


        # =================================================
        # PLANT INFORMATION
        # =================================================

        col1, col2, col3 = st.columns(3)

        with col1:

            st.write("📍 **Location**")

            st.write(
                plant["location"] or "Not specified"
            )

        with col2:

            st.write("💧 **Watering**")

            st.write(
                f"Every {plant['watering_days']} days"
            )

        with col3:

            st.write("🌱 **Fertilizing**")

            st.write(
                f"Every {plant['fertilizer_days']} days"
            )


        st.divider()


        # =================================================
        # LAST CARE
        # =================================================

        col1, col2 = st.columns(2)

        with col1:

            st.write("💧 **Last Watered**")

            if plant["last_watered"] is None:

                st.write(
                    "Not done yet"
                )

            else:

                st.write(
                    plant["last_watered"]
                )


        with col2:

            st.write("🌱 **Last Fertilized**")

            if plant["last_fertilized"] is None:

                st.write(
                    "Not done yet"
                )

            else:

                st.write(
                    plant["last_fertilized"]
                )


        st.divider()


        # =================================================
        # REMINDER TIME
        # =================================================

        reminder_display = datetime.strptime(
            plant["reminder_time"],
            "%H:%M"
        ).strftime("%I:%M %p")

        st.write(
            f"⏰ **Current Reminder:** {reminder_display}"
        )


        new_reminder_time = st.time_input(
            "Change Reminder Time",
            value=datetime.strptime(
                plant["reminder_time"],
                "%H:%M"
            ).time(),
            step=900,
            format="12h",
            key=f"reminder_time_{plant['id']}"
        )


        if st.button(
            "💾 Save Reminder Time",
            key=f"save_reminder_{plant['id']}",
            use_container_width=True
        ):

            reminder_time_string = (
                new_reminder_time.strftime("%H:%M")
            )

            update_plant_reminder(
                plant["id"],
                st.session_state.user_id,
                reminder_time_string
            )

            st.success(
                f"⏰ Reminder updated to "
                f"{new_reminder_time.strftime('%I:%M %p')}."
            )

            st.rerun()


        st.divider()


        # =================================================
        # CARE ACTIONS
        # =================================================

        st.write("### 🌱 Care Actions")

        col1, col2, col3 = st.columns(3)

        with col1:

            if st.button(
                "💧 Water Plant",
                key=f"water_{plant['id']}",
                use_container_width=True
            ):

                water_user_plant(
                    plant["id"],
                    st.session_state.user_id
                )

                st.success(
                    f"{plant['name']} watered!"
                )

                st.rerun()


        with col2:

            if st.button(
                "🌱 Fertilize",
                key=f"fertilize_{plant['id']}",
                use_container_width=True
            ):

                fertilize_user_plant(
                    plant["id"],
                    st.session_state.user_id
                )

                st.success(
                    f"{plant['name']} fertilized."
                )

                st.rerun()


        with col3:

            if st.button(
                "🗑️ Delete Plant",
                key=f"delete_{plant['id']}",
                use_container_width=True
            ):

                remove_plant(
                    plant["id"],
                    st.session_state.user_id
                )

                st.success(
                    f"{plant['name']} deleted."
                )

                st.rerun()


        # =================================================
        # CARE HISTORY
        # =================================================

        with st.expander("📋 View Care History"):

            history = get_plant_history(
                plant["id"]
            )

            if history:

                for record in history:

                    st.write(
                        f"**{record['date']}** — "
                        f"{record['action']}"
                    )

            else:

                st.info(
                    "No care history yet."
                )
