import streamlit as st


def sidebar():

    with st.sidebar:

        # ---------------------------------------
        # Logo
        # ---------------------------------------

        st.image(
            "https://img.icons8.com/color/96/artificial-intelligence.png",
            width=80
        )

        st.title("Enterprise RAG")

        st.caption("Secure AI Knowledge Platform")

        st.divider()

        # ---------------------------------------
        # User Information
        # ---------------------------------------

        username = st.session_state.get("username", "Guest")
        role = st.session_state.get("role", "Unknown")

        st.success(f"👤 {username}")
        st.info(f"🔐 Role : {role}")

        st.divider()

        # ---------------------------------------
        # Navigation
        # ---------------------------------------

        page = st.radio(

            "Navigation",

            [

                "🏠 Home",

                "📄 Upload Documents",

                "💬 AI Chat",

                "📂 Documents",

                "📊 Analytics",

                "📋 Audit Logs",

                "👥 User Management",

                "⚙️ Settings",

                "🚪 Logout"

            ]

        )

        st.divider()

        # ---------------------------------------
        # System Status
        # ---------------------------------------

        st.markdown("### 🟢 System Status")

        st.write("✅ FastAPI")

        st.write("✅ Mistral AI")

        st.write("✅ ChromaDB")

        st.write("✅ Guardrails")

        st.write("✅ RBAC")

        st.write("✅ Audit Logging")

        st.divider()

        st.caption("Enterprise RAG v1.0")

        return page