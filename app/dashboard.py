import sys
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT_DIR)   

import streamlit as st
import requests

from app.ui.login import login_page
from app.ui.home import home_page
from app.ui.upload import upload_page
from app.ui.chat import chat_page
from app.ui.documents import documents_page
from app.ui.analytics import analytics_page
from app.ui.audit import audit_page
from app.ui.users import users_page
from app.ui.settings import settings_page


# ====================================================
# CONFIG
# ====================================================

API = "http://localhost:8000"

st.set_page_config(
    page_title="Enterprise Secure RAG",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====================================================
# CSS
# ====================================================

st.markdown("""
<style>

#MainMenu{visibility:hidden;}
footer{visibility:hidden;}
header{visibility:hidden;}

.block-container{
    padding-top:1rem;
}

section[data-testid="stSidebar"]{
    background:#0E1117;
}

.sidebar-title{
    font-size:28px;
    font-weight:bold;
    color:white;
}

.metric-card{
    background:#1C1F26;
    border-radius:15px;
    padding:18px;
    box-shadow:0px 0px 12px rgba(0,0,0,.15);
}

.chat-user{
    background:#1E293B;
    padding:10px;
    border-radius:10px;
    margin-bottom:10px;
}

.chat-ai{
    background:#123524;
    padding:10px;
    border-radius:10px;
    margin-bottom:15px;
}

</style>
""", unsafe_allow_html=True)

# ====================================================
# SESSION
# ====================================================

defaults = {
    "logged_in": False,
    "token": "",
    "username": "",
    "role": "",
    "page": "Dashboard"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ====================================================
# LOGIN
# ====================================================

if not st.session_state.logged_in:
    login_page()
    st.stop()

# ====================================================
# BACKEND STATUS
# ====================================================

backend_online = False

try:
    requests.get(f"{API}/docs", timeout=2)
    backend_online = True
except:
    backend_online = False

# ====================================================
# SIDEBAR
# ====================================================

with st.sidebar:

    st.markdown(
        "<div class='sidebar-title'>🏢 Enterprise RAG</div>",
        unsafe_allow_html=True
    )

    st.caption("Secure Enterprise Document Assistant")

    st.divider()

    st.write(f"👤 **{st.session_state.username}**")
    st.write(f"🔐 **{st.session_state.role}**")

    st.divider()

    pages = {
        "🏠 Dashboard":"Dashboard",
        "📄 Upload Documents":"Upload",
        "💬 AI Chat":"Chat",
        "📚 Documents":"Documents",
        "📊 Analytics":"Analytics",
        "📋 Audit Logs":"Audit",
    }

    if st.session_state.role=="Admin":
        pages["👥 User Management"]="Users"

    pages["⚙️ Settings"]="Settings"

    for label,value in pages.items():

        if st.button(label,use_container_width=True):

            st.session_state.page=value

    st.divider()

    st.subheader("System Status")

    if backend_online:
        st.success("🟢 FastAPI Online")
    else:
        st.error("🔴 FastAPI Offline")

    st.success("🟢 Streamlit")

    st.info(f"Role : {st.session_state.role}")

    st.divider()

    if st.button("🚪 Logout",use_container_width=True):

        for key in [
            "logged_in",
            "token",
            "username",
            "role",
            "page"
        ]:

            if key=="page":
                st.session_state[key]="Dashboard"

            elif key=="logged_in":
                st.session_state[key]=False

            else:
                st.session_state[key]=""

        st.rerun()

# ====================================================
# HEADER
# ====================================================

col1,col2,col3=st.columns([7,2,1])

with col1:

    st.title(st.session_state.page)

with col2:

    if backend_online:
        st.success("🟢 Backend Running")
    else:
        st.error("🔴 Backend Down")

with col3:

    st.write("")

st.divider()

# ====================================================
# ROUTER
# ====================================================

page=st.session_state.page

if page=="Dashboard":
    home_page()

elif page=="Upload":
    upload_page()

elif page=="Chat":
    chat_page()

elif page=="Documents":
    documents_page()

elif page=="Analytics":
    analytics_page()

elif page=="Audit":
    audit_page()

elif page=="Users":
    users_page()

elif page=="Settings":
    settings_page()