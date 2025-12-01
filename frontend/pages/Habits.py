import streamlit as st
from utils.api import create_habit, get_habits, check_habit, delete_habit, update_habit

workspace_id = st.session_state.get("workspace_id")

if not workspace_id:
    st.warning("Please select a workspace from the sidebar.")
    st.stop()

st.title("🔥 Habit Tracker 🔥")

# -----------------------------
# INIT REFRESH STATE
# -----------------------------
if "refresh" not in st.session_state:
    st.session_state.refresh = False

# -----------------------------
# ADD HABIT FORM
# -----------------------------
with st.form("habit_form"):
    st.subheader("➕ Add Habit")
    name = st.text_input("Habit name")
    description = st.text_area("Description")
    if st.form_submit_button("Add"):
        if name.strip() == "":
            st.warning("Please enter a habit name.")
        else:
            create_habit({
                "name": name,
                "description": description,
                "workspace_id": workspace_id,
                "done": False
            })
            st.success(f"✅ Habit '{name}' added!")
            st.session_state.refresh = not st.session_state.refresh

st.markdown("---")
st.subheader("📋 Your Habits")

# -----------------------------
# GET HABITS
# -----------------------------
habits = get_habits(workspace_id)

if not habits:
    st.info("No habits yet. Add one above!")
else:
    for h in habits:
        # Determine color and emoji based on done status
        status_emoji = "✅" if h.get("done", False) else "🕒"
        card_color = "#DFF7DF" if h.get("done", False) else "#FFF9E6"

        # Display habit card without showing _id
        st.markdown(
            f"<div style='background:{card_color}; padding:15px; border-radius:12px; margin-bottom:10px;'>"
            f"<h3>{status_emoji} {h['name']}</h3>"
            f"<p>{h.get('description','')}</p>"
            f"</div>",
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        # Mark as done
        with col1:
            if st.button("✔ Done", key=f"done_{h['_id']}"):
                check_habit(h["_id"])
                st.session_state.refresh = not st.session_state.refresh

        # Modify habit
        with col2:
            if st.button("✏️ Modify", key=f"modify_{h['_id']}"):
                new_name = st.text_input("New name", value=h["name"], key=f"name_{h['_id']}")
                new_desc = st.text_area("New description", value=h.get("description",""), key=f"desc_{h['_id']}")
                if st.button("Save changes", key=f"save_{h['_id']}"):
                    update_habit(h["_id"], {"name": new_name, "description": new_desc})
                    st.success("Habit updated!")
                    st.session_state.refresh = not st.session_state.refresh

        # Delete habit
        with col3:
            if st.button("🗑 Delete", key=f"delete_{h['_id']}"):
                delete_habit(h["_id"])
                st.warning(f"Habit '{h['name']}' deleted.")
                st.session_state.refresh = not st.session_state.refresh

        st.markdown("---")
