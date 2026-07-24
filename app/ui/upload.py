import streamlit as st
import requests

API = "http://localhost:8000"


def upload_page():

    st.title("📄 Document Upload")

    st.write(
        "Upload enterprise documents to the secure knowledge base."
    )

    st.divider()

    # --------------------------------------------------
    # RBAC CHECK
    # --------------------------------------------------

    if st.session_state.role != "Admin":

        st.error("❌ Only Admin users can upload documents.")

        st.info(
            "Please contact an administrator if you need upload access."
        )

        return

    # --------------------------------------------------
    # FILE DETAILS
    # --------------------------------------------------

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    department = st.selectbox(
        "Department",
        [
            "Admin",
            "HR",
            "Finance",
            "Engineering",
            "Legal",
            "Marketing",
            "Sales"
        ]
    )

    st.write("")

    if uploaded_file:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Filename",
                uploaded_file.name
            )

        with col2:
            st.metric(
                "Type",
                uploaded_file.type
            )

        with col3:
            st.metric(
                "Size (KB)",
                round(uploaded_file.size / 1024, 2)
            )

        st.divider()

        if st.button(
            "⬆ Upload Document",
            use_container_width=True
        ):

            with st.spinner(
                "Uploading document..."
            ):

                headers = {
                    "Authorization":
                    f"Bearer {st.session_state.token}"
                }

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file,
                        "application/pdf"
                    )
                }

                data = {
                    "department": department
                }

                try:

                    response = requests.post(
                        f"{API}/upload",
                        headers=headers,
                        files=files,
                        data=data
                    )

                except Exception:

                    st.error(
                        "Unable to connect to backend."
                    )

                    return

            if response.status_code == 200:

                st.success(
                    "✅ Document uploaded successfully!"
                )

                st.balloons()

                st.json(response.json())

            else:

                st.error("Upload Failed")

                st.json(response.json())

    st.divider()

    # --------------------------------------------------
    # INFORMATION
    # --------------------------------------------------

    st.subheader("📚 Upload Workflow")

    st.info("""
1️⃣ Upload PDF

↓

2️⃣ Extract Text

↓

3️⃣ Split into Chunks

↓

4️⃣ Generate Mistral Embeddings

↓

5️⃣ Store in ChromaDB

↓

6️⃣ Add Department Metadata

↓

7️⃣ Ready for Enterprise Search
""")

    st.divider()

    # --------------------------------------------------
    # SECURITY
    # --------------------------------------------------

    st.subheader("🛡 Security Features")

    c1, c2 = st.columns(2)

    with c1:

        st.success("✔ Admin-only Upload")

        st.success("✔ JWT Authentication")

        st.success("✔ Audit Logging")

        st.success("✔ Department Tagging")

    with c2:

        st.success("✔ Chroma Storage")

        st.success("✔ Metadata Storage")

        st.success("✔ Enterprise Retrieval")

        st.success("✔ RAG Ready")