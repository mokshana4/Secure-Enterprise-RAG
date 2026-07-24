import streamlit as st
import requests
import jwt

API = "http://localhost:8000"

def login_page():

    st.markdown(
        """
        <h1 style='text-align:center;'>
        🏢 Enterprise Secure RAG
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <h4 style='text-align:center;color:gray;'>
        AI-Powered Enterprise Knowledge Assistant
        </h4>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    left, center, right = st.columns([1,2,1])

    with center:

        st.markdown("### Login")

        username = st.text_input(
            "Username",
            placeholder="Enter username"
        )

        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter password"
        )

        st.write("")

        login = st.button(
            "Login",
            use_container_width=True
        )

        if login:

            if username == "" or password == "":

                st.error("Please enter username and password.")
                return

            with st.spinner("Authenticating..."):

                try:

                    response = requests.post(
                        f"{API}/login",
                        json={
                            "username": username,
                            "password": password,
                            "role": ""
                        }
                    )

                except Exception:

                    st.error("Backend server is not running.")
                    return

            if response.status_code != 200:

                st.error("Unable to connect to backend.")
                return

            data = response.json()

            if "access_token" not in data:

                st.error(data.get("error", "Invalid Credentials"))
                return

            token = data["access_token"]

            payload = jwt.decode(
                token,
                options={"verify_signature": False}
            )

            st.session_state.logged_in = True
            st.session_state.token = token
            st.session_state.username = payload["sub"]
            st.session_state.role = payload["role"]

            st.success("Login Successful!")

            st.rerun()

    st.write("")
    st.write("")

    st.caption(
        "Secure Enterprise Retrieval-Augmented Generation Platform"
    )