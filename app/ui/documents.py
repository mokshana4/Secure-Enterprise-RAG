import streamlit as st
import os
import pandas as pd
from datetime import datetime

DOCUMENTS_DIR = "documents"

print("DOCUMENTS.PY LOADED")

def documents_page():

    st.title("📂 Enterprise Documents")

    st.write(
        "Browse and manage all enterprise documents stored in the system."
    )

    st.divider()

    if not os.path.exists(DOCUMENTS_DIR):

        st.warning("Documents folder does not exist.")

        return

    files = []

    for file in os.listdir(DOCUMENTS_DIR):

        path = os.path.join(
            DOCUMENTS_DIR,
            file
        )

        if os.path.isfile(path):

            size = round(
                os.path.getsize(path) / 1024,
                2
            )

            modified = datetime.fromtimestamp(
                os.path.getmtime(path)
            )

            files.append({

                "Document": file,

                "Size (KB)": size,

                "Modified": modified.strftime(
                    "%d-%m-%Y %H:%M"
                )
            })

    if len(files) == 0:

        st.info("No documents uploaded.")

        return

    df = pd.DataFrame(files)

    # ----------------------------
    # Dashboard Metrics
    # ----------------------------

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Documents",
            len(df)
        )

    with c2:

        st.metric(
            "Total Size (MB)",
            round(df["Size (KB)"].sum()/1024,2)
        )

    with c3:

        st.metric(
            "PDF Files",
            len(df)
        )

    st.divider()

    # ----------------------------
    # Search
    # ----------------------------

    search = st.text_input(
        "🔍 Search document"
    )

    if search:

        df = df[
            df["Document"].str.contains(
                search,
                case=False
            )
        ]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ----------------------------
    # Document Preview
    # ----------------------------

    selected = st.selectbox(
        "Select Document",
        df["Document"]
    )

    if selected:

        path = os.path.join(
            DOCUMENTS_DIR,
            selected
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write("### Information")

            st.write(
                f"**Filename:** {selected}"
            )

            st.write(
                f"**Size:** {round(os.path.getsize(path)/1024,2)} KB"
            )

            st.write(
                f"**Uploaded:** {datetime.fromtimestamp(os.path.getmtime(path))}"
            )

        with col2:

            with open(path, "rb") as pdf:

                st.download_button(

                    "⬇ Download",

                    pdf,

                    file_name=selected,

                    mime="application/pdf",

                    use_container_width=True

                )

        st.divider()

        if st.button(
            "🗑 Delete Document",
            use_container_width=True
        ):

            try:

                os.remove(path)

                st.success(
                    "Document deleted."
                )

                st.rerun()

            except Exception as e:

                st.error(str(e))