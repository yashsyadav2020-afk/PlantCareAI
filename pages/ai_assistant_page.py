import streamlit as st

from ai_assistant import analyze_plant
from plant_manager import (
    get_user_plants,
    save_plant_diagnostic
)


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()


# ---------------- PAGE HEADER ----------------

st.title("🤖 AI Plant Assistant")

st.write(
    "Upload a photo of your plant and get an AI-powered "
    "health and care analysis."
)

st.divider()


# ---------------- GET USER PLANTS ----------------

plants = get_user_plants(
    st.session_state.user_id
)

if not plants:
    st.info(
        "🌱 Please add a plant first before using AI diagnosis."
    )
    st.stop()


plant_options = {
    plant["name"]: plant["id"]
    for plant in plants
}


# ---------------- PLANT SELECTION ----------------

st.subheader("🌿 Select Your Plant")

selected_plant = st.selectbox(
    "Choose the plant you want to analyze",
    list(plant_options.keys())
)


# ---------------- IMAGE + INFORMATION ----------------

st.subheader("📷 Plant Information")

col1, col2 = st.columns(2, gap="large")

with col1:

    with st.container(border=True):

        st.markdown("### 📸 Upload Image")

        uploaded_image = st.file_uploader(
            "Choose a clear photo of your plant",
            type=["jpg", "jpeg", "png"],
            help="Use a clear photo where the leaves and overall plant are visible."
        )

        st.caption(
            "Supported formats: JPG, JPEG, PNG"
        )


with col2:

    with st.container(border=True):

        st.markdown("### 📝 Additional Information")

        extra_info = st.text_area(
            "Describe any symptoms or concerns",
            placeholder=(
                "Example: Leaves are turning yellow and "
                "the plant is kept near a window."
            ),
            height=150
        )

        st.caption(
            "Optional information helps the AI understand your plant better."
        )


# ---------------- IMAGE PREVIEW ----------------

if uploaded_image:

    st.divider()

    st.subheader("🖼️ Image Preview")

    with st.container(border=True):

        st.image(
            uploaded_image,
            caption=f"{selected_plant} — Uploaded Image",
            use_container_width=True
        )


# ---------------- ANALYZE BUTTON ----------------

if uploaded_image:

    st.divider()

    if st.button(
        "🔍 Analyze Plant",
        use_container_width=True
    ):

        with st.spinner(
            "🤖 AI is analyzing your plant..."
        ):

            image_bytes = uploaded_image.getvalue()

            result = analyze_plant(
                image_bytes,
                uploaded_image.type,
                extra_info
            )


        # ---------------- AI REPORT ----------------

        st.divider()

        st.subheader("🌿 AI Plant Care Report")

        with st.container(border=True):

            st.markdown(result)


        # ---------------- SAVE DIAGNOSIS ----------------

        if (
            not result.startswith("⚠️")
            and not result.startswith("Unable")
        ):

            save_plant_diagnostic(
                st.session_state.user_id,
                plant_options[selected_plant],
                result
            )

            st.success(
                "✅ Diagnosis saved to Diagnostic History."
            )

else:

    st.info(
        "📷 Upload a plant image above to start the AI analysis."
    )