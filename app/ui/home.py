import streamlit as st
import requests

API = "http://localhost:8000"


def home_page():

    st.markdown("## 👋 Welcome")

    st.write(
        f"Welcome **{st.session_state.username}**! "
        "This dashboard provides secure access to enterprise documents using "
        "Retrieval-Augmented Generation (RAG), Role-Based Access Control (RBAC), "
        "Guardrails, and Audit Logging."
    )

    st.write("")

    # ----------------------------------------------------
    # STATUS CARDS
    # ----------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "👤 User",
            st.session_state.username
        )

    with c2:
        st.metric(
            "🔐 Role",
            st.session_state.role
        )

    with c3:
        st.metric(
            "🤖 LLM",
            "Mistral"
        )

    with c4:
        st.metric(
            "🗄️ Vector DB",
            "Chroma"
        )

    st.divider()

    # ----------------------------------------------------
    # SYSTEM STATUS
    # ----------------------------------------------------

    left, right = st.columns([2,1])

    with left:

        st.subheader("🚀 Enterprise AI Platform")

        st.success("✅ Authentication Enabled")

        st.success("✅ JWT Authorization")

        st.success("✅ Role-Based Access Control")

        st.success("✅ Audit Logging")

        st.success("✅ Guardrails")

        st.success("✅ Chroma Vector Database")

        st.success("✅ Mistral Embeddings")

        st.success("✅ Enterprise Document Search")

    with right:

        st.subheader("🟢 Services")

        try:

            r = requests.get(f"{API}/docs")

            if r.status_code == 200:
                st.success("Backend Online")

            else:
                st.error("Backend Offline")

        except:

            st.error("Backend Offline")

        st.success("Dashboard Running")
        st.success("Streamlit Connected")

    st.divider()

    # ----------------------------------------------------
    # FEATURES
    # ----------------------------------------------------

    st.subheader("✨ Features")

    col1, col2 = st.columns(2)

    with col1:

        st.info("""
### 📄 Secure Document Upload

- Upload PDFs

- Automatic Chunking

- Embeddings Generation

- Chroma Storage

- Department Metadata
""")

        st.info("""
### 💬 Enterprise Chat

- RAG

- Source Retrieval

- Secure Answers

- Context Aware

- Hallucination Reduction
""")

    with col2:

        st.info("""
### 🛡 Security

- JWT Login

- RBAC

- Prompt Injection Protection

- PII Redaction

- Audit Logging
""")

        st.info("""
### 📊 Monitoring

- User Activity

- Upload Tracking

- Search Tracking

- Chat Monitoring

- Enterprise Logs
""")

    st.divider()

    # ----------------------------------------------------
    # TECHNOLOGY STACK
    # ----------------------------------------------------

    st.subheader("⚙ Technology Stack")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        st.markdown("""
### Backend

- FastAPI

- Python

- JWT

- Docker
""")

    with tech2:

        st.markdown("""
### AI Stack

- LangChain

- Mistral AI

- ChromaDB

- RAG
""")

    with tech3:

        st.markdown("""
### Frontend

- Streamlit

- REST API

- Enterprise Dashboard
""")

    st.divider()

    # ----------------------------------------------------
    # QUICK ACTIONS
    # ----------------------------------------------------

    st.subheader("⚡ Quick Actions")

    a1, a2, a3 = st.columns(3)

    with a1:

        if st.button(
            "📄 Upload Document",
            use_container_width=True
        ):
            st.session_state.page = "Upload"
            st.rerun()

    with a2:

        if st.button(
            "💬 Start Chat",
            use_container_width=True
        ):
            st.session_state.page = "Chat"
            st.rerun()

    with a3:

        if st.button(
            "📋 View Audit Logs",
            use_container_width=True
        ):
            st.session_state.page = "Audit"
            st.rerun()

    st.divider()

    st.caption(
        "Enterprise Secure RAG • Powered by FastAPI • LangChain • Chroma • Mistral AI"
    )