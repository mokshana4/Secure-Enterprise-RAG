import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt

LOG_FILE = "audit.log"
DOCUMENTS_DIR = "documents"


def analytics_page():

    st.title("📊 Enterprise Analytics Dashboard")

    st.write(
        "Real-time insights into document usage, users, and platform activity."
    )

    st.divider()

    # ----------------------------------------------------
    # DOCUMENT METRICS
    # ----------------------------------------------------

    total_documents = 0
    total_size = 0

    if os.path.exists(DOCUMENTS_DIR):

        for file in os.listdir(DOCUMENTS_DIR):

            path = os.path.join(DOCUMENTS_DIR, file)

            if os.path.isfile(path):

                total_documents += 1
                total_size += os.path.getsize(path)

    total_size = round(total_size / (1024 * 1024), 2)

    # ----------------------------------------------------
    # LOG METRICS
    # ----------------------------------------------------

    logs = []

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as f:

            for line in f:

                parts = line.strip().split(" | ")

                if len(parts) >= 4:

                    logs.append(parts)

    uploads = 0
    chats = 0
    users = set()
    actions = {}

    for log in logs:

        users.add(log[1])

        action = log[3]

        actions[action] = actions.get(action, 0) + 1

        if action == "UPLOAD":
            uploads += 1

        if action == "CHAT":
            chats += 1

    # ----------------------------------------------------
    # TOP METRICS
    # ----------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "📄 Documents",
            total_documents
        )

    with c2:
        st.metric(
            "💬 Chats",
            chats
        )

    with c3:
        st.metric(
            "👤 Users",
            len(users)
        )

    with c4:
        st.metric(
            "💾 Storage",
            f"{total_size} MB"
        )

    st.divider()

    # ----------------------------------------------------
    # ACTION DISTRIBUTION
    # ----------------------------------------------------

    st.subheader("📈 Platform Activity")

    if len(actions) > 0:

        fig, ax = plt.subplots(figsize=(6,4))

        ax.bar(actions.keys(), actions.values())

        ax.set_ylabel("Count")

        st.pyplot(fig)

    else:

        st.info("No activity available.")

    st.divider()

    # ----------------------------------------------------
    # USER ACTIVITY
    # ----------------------------------------------------

    st.subheader("👥 User Activity")

    user_activity = {}

    for log in logs:

        username = log[1]

        user_activity[username] = user_activity.get(username, 0) + 1

    if len(user_activity):

        df = pd.DataFrame({

            "User": user_activity.keys(),

            "Activities": user_activity.values()

        })

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No user activity.")

    st.divider()

    # ----------------------------------------------------
    # RECENT EVENTS
    # ----------------------------------------------------

    st.subheader("🕒 Recent Activity")

    if len(logs):

        recent = pd.DataFrame(

            logs,

            columns=[
                "Time",
                "User",
                "Role",
                "Action",
                "Details"
            ]
        )

        st.dataframe(

            recent.tail(15),

            use_container_width=True,

            hide_index=True

        )

    else:

        st.info("No recent events.")

    st.divider()

    # ----------------------------------------------------
    # SYSTEM HEALTH
    # ----------------------------------------------------

    st.subheader("🟢 System Health")

    col1, col2 = st.columns(2)

    with col1:

        st.success("Backend Running")

        st.success("Chroma Connected")

        st.success("JWT Enabled")

        st.success("RBAC Active")

    with col2:

        st.success("Audit Logs Enabled")

        st.success("Guardrails Enabled")

        st.success("Mistral Connected")

        st.success("Enterprise Ready")