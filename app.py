import streamlit as st
from database import create_tables
from auth import show_login, show_register

st.set_page_config(
    page_title="PlantCare AI",
    page_icon="🌱",
    layout="wide"
)

# Create database tables
create_tables()

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_name" not in st.session_state:
    st.session_state.user_name = None


# -----------------------------
# LOGIN / REGISTER
# -----------------------------

def login_page():

    st.title("🌱 PlantCare AI")
    st.write("AI-powered plant care and monitoring system.")

    login_tab, register_tab = st.tabs(
        ["🔐 Login", "📝 Create Account"]
    )

    with login_tab:
        show_login()

    with register_tab:
        show_register()


# -----------------------------
# LOGOUT
# -----------------------------

def logout():
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.user_name = None
    st.rerun()


# -----------------------------
# NAVIGATION
# -----------------------------

if not st.session_state.logged_in:

    login = st.Page(
        login_page,
        title="Login",
        icon=":material/login:"
    )

    pg = st.navigation([login])

else:

    dashboard = st.Page(
        "pages/dashboard.py",
        title="Dashboard",
        icon=":material/dashboard:",
        default=True
    )

    my_plants = st.Page(
        "pages/my_plants.py",
        title="My Plants",
        icon=":material/yard:"
    )

    add_plant = st.Page(
        "pages/add_plant.py",
        title="Add Plant",
        icon=":material/add_circle:"
    )

    ai_assistant = st.Page(
        "pages/ai_assistant_page.py",
        title="AI Plant Assistant",
        icon=":material/smart_toy:"
    )

    diagnostic_history = st.Page(
        "pages/diagnostic_history.py",
        title="Diagnostic History",
        icon=":material/history:"
        )

    settings = st.Page(
        "pages/settings.py",
        title="Settings",
        icon=":material/settings:"
    )

    logout_page = st.Page(
        logout,
        title="Logout",
        icon=":material/logout:"
    )

    pg = st.navigation(
        {
            "PlantCare": [
                dashboard,
                my_plants,
                add_plant,
                ai_assistant,
                diagnostic_history,
            ],
            "Account": [
                settings,
                logout_page,
            ]
        }
    )

pg.run()