import streamlit as st
from utils.api import get_tasks, create_task, update_task, delete_task
from datetime import datetime

workspace_id = st.session_state.get("workspace_id")

if not workspace_id:
    st.warning("Please select a workspace from the sidebar.")
    st.stop()

st.title("📌 Tasks")

# -----------------------------
# INIT REFRESH STATE
# -----------------------------
if "refresh" not in st.session_state:
    st.session_state.refresh = False

# -----------------------------
# CREATE TASK FORM
# -----------------------------
with st.form("create_task"):
    st.subheader("➕ Add Task")
    title = st.text_input("Title")
    description = st.text_area("Description")
    priority = st.selectbox("Priority", ["low", "medium", "high"])
    status = "to_do"
    tags = st.text_input("Tags (comma separated)")
    deadline = st.date_input("Deadline")
    
    if st.form_submit_button("Add"):
        if title.strip() == "":
            st.warning("Please enter a task title.")
        else:
            create_task({
                "title": title,
                "description": description,
                "priority": priority,
                "status": status,
                "tags": tags.split(",") if tags else [],
                "deadline": str(deadline),
                "workspace_id": workspace_id
            })
            st.success(f"✅ Task '{title}' added!")
            st.session_state.refresh = not st.session_state.refresh

st.markdown("---")
st.subheader("📊 Your Tasks")

# -----------------------------
# DISPLAY TASKS
# -----------------------------
tasks = get_tasks(workspace_id)

if not tasks:
    st.info("No tasks yet! Add one above.")
else:
    status_colors = {"to_do": "#FFF9E6", "in_progress": "#D0E6FF", "done": "#DFF7DF"}
    status_emojis = {"to_do": "📝", "in_progress": "🚧", "done": "✅"}
    
    for t in tasks:
        card_color = status_colors.get(t["status"], "#FFFFFF")
        emoji = status_emojis.get(t["status"], "")
        
        st.markdown(
            f"<div style='background:{card_color}; padding:15px; border-radius:12px; margin-bottom:10px;'>"
            f"<h3>{emoji} {t['title']}</h3>"
            f"<p>{t.get('description','')}</p>"
            f"<p><strong>Priority:</strong> {t.get('priority','')}</p>"
            f"<p><strong>Status:</strong> {t.get('status','')}</p>"
            f"<p><strong>Tags:</strong> {', '.join(t.get('tags', []))}</p>"
            f"<p><strong>Deadline:</strong> {t.get('deadline','')}</p>"
            f"</div>",
            unsafe_allow_html=True
        )
        
        col1, col2 = st.columns([1, 1])
        
        # Modify task
        with col1:
            if st.button("✏️ Modify", key=f"modify_{t['_id']}"):
                new_title = st.text_input("New title", value=t["title"], key=f"title_{t['_id']}")
                new_description = st.text_area("New description", value=t.get("description",""), key=f"desc_{t['_id']}")
                new_priority = st.selectbox(
                    "Priority", ["low","medium","high"],
                    index=["low","medium","high"].index(t.get("priority","low")),
                    key=f"prio_{t['_id']}"
                )
                new_tags = st.text_input("Tags (comma separated)", value=",".join(t.get("tags",[])), key=f"tags_{t['_id']}")
                new_deadline = st.date_input(
                    "Deadline",
                    value=datetime.strptime(t.get("deadline", datetime.today().strftime("%Y-%m-%d")), "%Y-%m-%d"),
                    key=f"deadline_{t['_id']}"
                )
                
                if st.button("Save changes", key=f"save_{t['_id']}"):
                    update_task(t["_id"], {
                        "title": new_title,
                        "description": new_description,
                        "priority": new_priority,
                        "tags": new_tags.split(",") if new_tags else [],
                        "deadline": str(new_deadline)
                    })
                    st.success("Task updated!")
                    st.session_state.refresh = not st.session_state.refresh
        
        # Delete task
        with col2:
            if st.button("🗑 Delete", key=f"delete_{t['_id']}"):
                delete_task(t["_id"])
                st.warning(f"Task '{t['title']}' deleted.")
                st.session_state.refresh = not st.session_state.refresh
        
        st.markdown("---")
