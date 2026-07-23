import streamlit as st
import sqlite3
import pandas as pd
import os

st.set_page_config(
    page_title="Enterprise RAG Dashboard",
    layout="wide"
)

st.title("🏢 Enterprise Secure RAG Dashboard")

# Get project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "enterprise_rag.db"
)

conn = sqlite3.connect(
    DB_PATH,
    check_same_thread=False
)

cursor = conn.cursor()

# Total Logs
cursor.execute(
    "SELECT COUNT(*) FROM audit_logs"
)
total_logs = cursor.fetchone()[0]

# Uploads
cursor.execute(
    "SELECT COUNT(*) FROM audit_logs WHERE action='UPLOAD'"
)
uploads = cursor.fetchone()[0]

# Chats
cursor.execute(
    "SELECT COUNT(*) FROM audit_logs WHERE action='CHAT'"
)
chats = cursor.fetchone()[0]

# PII Events
cursor.execute(
    "SELECT COUNT(*) FROM audit_logs WHERE action='PII_DETECTED'"
)
pii = cursor.fetchone()[0]

# Blocked Queries
cursor.execute(
    "SELECT COUNT(*) FROM audit_logs WHERE action='BLOCKED_QUERY'"
)
blocked = cursor.fetchone()[0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Uploads", uploads)
col2.metric("Chats", chats)
col3.metric("PII Events", pii)
col4.metric("Blocked", blocked)
col5.metric("Audit Logs", total_logs)

st.divider()

st.subheader("Recent Audit Logs")

df = pd.read_sql_query(
    """
    SELECT *
    FROM audit_logs
    ORDER BY id DESC
    LIMIT 50
    """,
    conn
)

st.dataframe(
    df,
    use_container_width=True
)