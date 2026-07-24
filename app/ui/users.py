import streamlit as st

from auth.database import users_db


def users_page():

    st.title("👥 User Management")

    st.write("Manage enterprise users and roles.")

    st.divider()

    if st.session_state.role != "Admin":

        st.error("Only Admin can access this page.")

        return

    st.subheader("Registered Users")

    for username, details in users_db.items():

        with st.container(border=True):

            col1, col2, col3 = st.columns([3,2,1])

            with col1:
                st.write(username)

            with col2:
                st.write(details["role"])

            with col3:

                if username != "admin":

                    if st.button(
                        "Delete",
                        key=f"delete_{username}"
                    ):

                        del users_db[username]

                        st.success("User deleted.")

                        st.rerun()

    st.divider()

    st.subheader("Create New User")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    role = st.selectbox(

        "Role",

        [

            "Admin",

            "HR",

            "Finance",

            "Engineering",

            "Legal",

            "Marketing"

        ]

    )

    if st.button("Create User"):

        if username in users_db:

            st.error("User already exists.")

        else:

            users_db[username] = {

                "password": password,

                "role": role

            }

            st.success("User created.")

            st.rerun()