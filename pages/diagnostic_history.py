import streamlit as st

from plant_manager import (
    get_user_diagnostics,
    remove_diagnostic,
    clear_user_diagnostics
)


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


# ---------------- PAGE HEADER ----------------

st.title("📋 AI Diagnostic History")

st.write(
    "View your previous AI plant health reports "
    "and manage your diagnosis history."
)

st.divider()


# ---------------- GET HISTORY ----------------

history = get_user_diagnostics(
    st.session_state.user_id
)


# ---------------- HISTORY OVERVIEW ----------------

st.subheader("📊 History Overview")

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.metric(
            "📋 Total Diagnoses",
            len(history)
        )

with col2:
    with st.container(border=True):

        if history:
            st.metric(
                "🌿 Plants Analyzed",
                len(set(record["plant_name"] for record in history))
            )
        else:
            st.metric(
                "🌿 Plants Analyzed",
                0
            )


# ---------------- MANAGE HISTORY ----------------

if history:

    st.divider()

    st.subheader("🧹 Manage History")

    with st.container(border=True):

        st.write(
            "Remove individual diagnosis reports or "
            "clear your complete diagnostic history."
        )

        if st.button(
            "🗑️ Clear All Diagnostic History",
            type="secondary",
            width="stretch"
        ):

            clear_user_diagnostics(
                st.session_state.user_id
            )

            st.success(
                "✅ All diagnostic history has been cleared."
            )

            st.rerun()


# ---------------- DIAGNOSTIC REPORTS ----------------

st.divider()

if not history:

    with st.container(border=True):

        st.subheader("🌱 No Diagnostic History")

        st.info(
            "You haven't analyzed any plants yet."
        )

        st.write(
            "Go to **AI Plant Assistant** to upload "
            "a plant image and generate your first AI report."
        )

else:

    st.subheader(
        f"📋 Previous Diagnoses ({len(history)})"
    )

    st.write(
        "Select a diagnosis below to view the complete AI report."
    )


    # ---------------- EACH DIAGNOSIS ----------------

    for record in history:

        with st.container(border=True):

            st.markdown(
                f"### 🌿 {record['plant_name']}"
            )

            st.caption(
                f"📅 Diagnosis Date: {record['date']}"
            )

            st.divider()

            with st.expander(
                "🔎 View Full Diagnosis"
            ):

                st.markdown(
                    record["report"]
                )

            st.divider()

            if st.button(
                "🗑️ Delete This Diagnosis",
                key=f"delete_diagnostic_{record['id']}",
                type="secondary",
                width="stretch"
            ):

                remove_diagnostic(
                    record["id"],
                    st.session_state.user_id
                )

                st.success(
                    "✅ Diagnosis deleted successfully."
                )

                st.rerun()