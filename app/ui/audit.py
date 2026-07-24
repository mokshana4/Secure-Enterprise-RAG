import streamlit as st
import pandas as pd
import os

LOG_FILE = "audit.log"


def audit_page():

    st.title("📋 Audit Logs")

    st.write(
        "Track all enterprise activities performed inside the platform."
    )

    st.divider()

    # -------------------------------
    # Check if log exists
    # -------------------------------

    if not os.path.exists(LOG_FILE):

        st.warning("No audit logs found.")

        return

    logs = []

    with open(LOG_FILE, "r") as file:

        for line in file:

            parts = line.strip().split(" | ")

            if len(parts) >= 4:

                logs.append({
                    "Time": parts[0],
                    "User": parts[1],
                    "Role": parts[2],
                    "Action": parts[3],
                    "Details": parts[4] if len(parts) > 4 else ""
                })

    df = pd.DataFrame(logs)

    # -------------------------------
    # Metrics
    # -------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Total Events",
            len(df)
        )

    with c2:
        st.metric(
            "Users",
            df["User"].nunique()
        )

    with c3:
        st.metric(
            "Actions",
            df["Action"].nunique()
        )

    with c4:
        st.metric(
            "Today's Logs",
            len(df.tail(20))
        )

    st.divider()

    # -------------------------------
    # Filters
    # -------------------------------

    col1, col2 = st.columns(2)

    with col1:

        users = ["All"] + sorted(df["User"].unique())

        selected_user = st.selectbox(
            "User",
            users
        )

    with col2:

        actions = ["All"] + sorted(df["Action"].unique())

        selected_action = st.selectbox(
            "Action",
            actions
        )

    filtered = df.copy()

    if selected_user != "All":
        filtered = filtered[
            filtered["User"] == selected_user
        ]

    if selected_action != "All":
        filtered = filtered[
            filtered["Action"] == selected_action
        ]

    st.divider()

    st.subheader("Activity Logs")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.download_button(
        "⬇ Download Logs",
        filtered.to_csv(index=False),
        "audit_logs.csv",
        "text/csv",
        use_container_width=True
    )