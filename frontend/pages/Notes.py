import streamlit as st
from utils.api import get_notes, create_note, update_note, delete_note

workspace_id = st.session_state.get("workspace_id")

if not workspace_id:
    st.warning("Please select a workspace from the sidebar.")
    st.stop()

st.title("📝 Notes")

# -----------------------------
# INIT REFRESH STATE
# -----------------------------
if "refresh" not in st.session_state:
    st.session_state.refresh = False

# -----------------------------
# CREATE NOTE FORM
# -----------------------------
with st.form("note_form"):
    st.subheader("➕ Create Note")
    title = st.text_input("Title")
    content = st.text_area("Content")
    tags = st.text_input("Tags (comma separated)")

    if st.form_submit_button("Add"):
        if title.strip() == "":
            st.warning("Please enter a title for the note.")
        else:
            create_note({
                "title": title,
                "content": content,
                "tags": tags.split(",") if tags else [],
                "workspace_id": workspace_id
            })
            st.success(f"✅ Note '{title}' added!")
            st.session_state.refresh = not st.session_state.refresh

st.markdown("---")
st.subheader("📋 Your Notes")

# -----------------------------
# DISPLAY NOTES
# -----------------------------
notes = get_notes(workspace_id)

if not notes:
    st.info("No notes yet. Add one above!")
else:
    for n in notes:
        card_color = "#FFF9E6"  # light yellow
        st.markdown(
            f"<div style='background:{card_color}; padding:15px; border-radius:12px; margin-bottom:10px;'>"
            f"<h3>🗒 {n['title']}</h3>"
            f"<p>{n.get('content','')}</p>"
            f"<p><strong>Tags:</strong> {', '.join(n.get('tags', []))}</p>"
            f"</div>",
            unsafe_allow_html=True
        )

        col1, col2 = st.columns([1, 1])

        # Modify note
        with col1:
            if st.button("✏️ Modify", key=f"modify_{n['_id']}"):
                new_title = st.text_input("New title", value=n["title"], key=f"title_{n['_id']}")
                new_content = st.text_area("New content", value=n.get("content",""), key=f"content_{n['_id']}")
                new_tags = st.text_input("New tags", value=",".join(n.get("tags", [])), key=f"tags_{n['_id']}")
                if st.button("Save changes", key=f"save_{n['_id']}"):
                    update_note(n["_id"], {
                        "title": new_title,
                        "content": new_content,
                        "tags": new_tags.split(",") if new_tags else []
                    })
                    st.success("Note updated!")
                    st.session_state.refresh = not st.session_state.refresh

        # Delete note
        with col2:
            if st.button("🗑 Delete", key=f"delete_{n['_id']}"):
                delete_note(n["_id"])
                st.warning(f"Note '{n['title']}' deleted.")
                st.session_state.refresh = not st.session_state.refresh

        st.markdown("---")
