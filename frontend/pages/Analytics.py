import streamlit as st
from utils.api import get_analytics
import pandas as pd
import json

workspace_id = st.session_state.get("workspace_id")

if not workspace_id:
    st.warning("Please select a workspace from the sidebar.")
    st.stop()

st.title("📊 Analytics Dashboard")

# --------------------------------------------------------
# GET DATA
# --------------------------------------------------------
data = get_analytics()

# Sécuriser la conversion : parser les éléments JSON s'ils sont en string
def parse_list_of_dicts(lst):
    result = []
    for item in lst:
        if isinstance(item, str):
            try:
                result.append(json.loads(item))
            except:
                pass  # skip if not JSON
        elif isinstance(item, dict):
            result.append(item)
    return result

tasks = parse_list_of_dicts(data.get("tasks", []))
habits = parse_list_of_dicts(data.get("habits", []))
notes = parse_list_of_dicts(data.get("notes", []))

# --------------------------------------------------------
# TASKS STATS
# --------------------------------------------------------
tasks_done = sum(1 for t in tasks if t.get("status") == "done")
tasks_total = len(tasks)
tasks_todo = tasks_total - tasks_done

st.subheader("📝 Tasks")
st.metric("Total tasks", tasks_total)
st.metric("Done tasks ✅", tasks_done)
st.metric("Pending tasks 🕒", tasks_todo)

# --------------------------------------------------------
# HABITS STATS
# --------------------------------------------------------
habits_done_today = sum(1 for h in habits if h.get("done", False))
st.subheader("🔥 Habits")
st.metric("Total habits", len(habits))
st.metric("Done today ✅", habits_done_today)

# --------------------------------------------------------
# NOTES
# --------------------------------------------------------
st.subheader("🗒 Notes")
st.write(f"Total notes: {len(notes)}")

# --------------------------------------------------------
# WORKSPACES
# --------------------------------------------------------
st.subheader("🎀 Workspaces Overview")
workspaces = data.get("workspaces", {}).get("workspaces", [])
if workspaces:
    df = pd.DataFrame(workspaces)
    st.dataframe(df)
else:
    st.info("No workspaces found.")
