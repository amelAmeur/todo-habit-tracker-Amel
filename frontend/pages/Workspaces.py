import streamlit as st
from utils.api import get_workspaces, create_workspace

workspace_id = st.session_state.get("workspace_id")

st.title("🎉 Manage Workspaces 🎉")

# -----------------------------
# CREATE WORKSPACE FORM
# -----------------------------
with st.form("workspace_form"):
    st.subheader("➕ Create New Workspace")
    name = st.text_input("Workspace name")
    description = st.text_area("Description")
    color = st.color_picker("Color", "#4CAF50")

    if st.form_submit_button("Create Workspace"):
        if name.strip() == "":
            st.warning("Please enter a workspace name.")
        else:
            create_workspace(name, description, color)
            st.success(f"✅ Workspace '{name}' created!")
            st.session_state.refresh = not st.session_state.get("refresh", False)

st.markdown("---")

# -----------------------------
# DISPLAY EXISTING WORKSPACES
# -----------------------------
st.subheader("📂 Existing Workspaces")
workspaces = get_workspaces()

if not workspaces:
    st.info("No workspaces yet. Add one above!")
else:
    for w in workspaces:
        card_color = w.get("color", "#EEEEEE")
        st.markdown(
            f"<div style='background:{card_color}; padding:15px; border-radius:12px; margin-bottom:10px;'>"
            f"<h3>🌟 {w['name']}</h3>"
            f"<p>{w.get('description', '')}</p>"
            f"</div>",
            unsafe_allow_html=True
        )
