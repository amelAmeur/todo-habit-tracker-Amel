import streamlit as st
from components.sidebar import workspace_sidebar

# --------------------------------------------------------
# 🌈 PAGE CONFIG
# --------------------------------------------------------
st.set_page_config(
    page_title="Productivity App",
    page_icon="✨",
    layout="wide"
)

# --------------------------------------------------------
# 🌟 ANIMATED HEADER
# --------------------------------------------------------
header_html = """
<style>
@keyframes slideIn {
    0% {transform: translateY(-50px); opacity: 0;}
    100% {transform: translateY(0); opacity: 1;}
}

.animated-header {
    font-size: 42px;
    font-weight: 700;
    color: #1A1A1A;
    background: linear-gradient(90deg, #4F8BF9, #6EC1E4, #4F8BF9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: slideIn 1s ease-out;
    text-align: center;
    margin-bottom: 40px;
}
</style>

<div class="animated-header">✨ Productivity Dashboard ✨</div>
"""

st.markdown(header_html, unsafe_allow_html=True)

# --------------------------------------------------------
# 🌈 CUSTOM CSS FOR CARDS AND BADGES
# --------------------------------------------------------
custom_css = """
<style>

    /* Main background */
    .stApp {
        background-color: #F5F7FA;
    }

    /* Card style */
    .card {
        padding: 20px;
        background: white;
        border-radius: 15px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
        border: 1px solid #E9ECEF;
        transition: 0.2s;
        margin-bottom: 20px;
    }
    .card:hover {
        transform: translateY(-3px);
        box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
    }

    /* Workspace badge */
    .badge {
        padding: 6px 14px;
        background: #E3EAFF;
        color: #1A4FFF;
        border-radius: 20px;
        font-size: 14px;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 20px;
    }

</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# --------------------------------------------------------
# 📌 SIDEBAR (Workspace selector + Navigation)
# --------------------------------------------------------
workspace_sidebar()

# --------------------------------------------------------
# 📌 WORKSPACE SELECTION CHECK
# --------------------------------------------------------
workspace_id = st.session_state.get("workspace_id")

if not workspace_id:
    st.info("👈 Please select a workspace from the left sidebar to continue.")
    st.stop()

# --------------------------------------------------------
# 📌 SELECTED WORKSPACE BADGE
# --------------------------------------------------------
st.markdown(f"<span class='badge'>Workspace ID: {workspace_id}</span>", unsafe_allow_html=True)

# --------------------------------------------------------
# 🎉 WELCOME MESSAGE
# --------------------------------------------------------
st.success("Welcome to your Productivity App ")

# --------------------------------------------------------
# 📊 DASHBOARD CARDS
# --------------------------------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        "<div class='card'>"
        "<h3>📅 Tasks</h3>"
        "<p>Manage and track your daily tasks efficiently.</p>"
        "</div>",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        "<div class='card'>"
        "<h3>📈 Analytics</h3>"
        "<p>Visualize your productivity trends.</p>"
        "</div>",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        "<div class='card'>"
        "<h3>📘 Notes</h3>"
        "<p>Save and organize your ideas instantly.</p>"
        "</div>",
        unsafe_allow_html=True
    )
