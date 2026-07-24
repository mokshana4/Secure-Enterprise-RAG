import streamlit as st
import requests

API = "http://localhost:8000"


def chat_page():

    st.title("💬 Enterprise AI Assistant")

    st.write(
        "Ask questions about your organization's documents."
    )

    st.divider()

    # -------------------------
    # Session State
    # -------------------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # -------------------------
    # Sidebar Info
    # -------------------------

    with st.expander("ℹ Session Information", expanded=False):

        st.write(f"**User:** {st.session_state.username}")
        st.write(f"**Role:** {st.session_state.role}")
        st.write("**LLM:** Mistral")
        st.write("**Vector DB:** Chroma")
        st.write("**Retrieval:** LangChain")

    # -------------------------
    # Chat History
    # -------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                sources = message.get("sources", [])

                if len(sources) > 0:

                    with st.expander("📄 Retrieved Sources"):

                        for i, source in enumerate(sources):

                            st.markdown(
                                f"### Source {i+1}"
                            )

                            st.write(
                                f"**Page:** {source.get('page','Unknown')}"
                            )

                            st.code(
                                source.get(
                                    "content",
                                    ""
                                )
                            )

                            st.divider()

    # -------------------------
    # User Prompt
    # -------------------------

    question = st.chat_input(
        "Ask anything about your enterprise documents..."
    )

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        headers = {
            "Authorization":
            f"Bearer {st.session_state.token}"
        }

        body = {
            "question": question
        }

        with st.chat_message("assistant"):

            with st.spinner("Searching documents..."):

                try:

                    response = requests.post(
                        f"{API}/chat",
                        headers=headers,
                        json=body
                    )

                except Exception:

                    st.error(
                        "Cannot connect to backend."
                    )

                    return

            if response.status_code != 200:

                st.error("Backend Error")

                return

            result = response.json()

            answer = result.get(
                "answer",
                "No answer."
            )

            sources = result.get(
                "sources",
                []
            )

            st.markdown(answer)

            if len(sources) > 0:

                with st.expander(
                    "📚 Sources"
                ):

                    for i, source in enumerate(sources):

                        st.markdown(
                            f"### Source {i+1}"
                        )

                        st.write(
                            f"**Page:** {source.get('page','Unknown')}"
                        )

                        st.code(
                            source.get(
                                "content",
                                ""
                            )
                        )

                        st.divider()

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                }
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🗑 Clear Conversation",
            use_container_width=True
        ):

            st.session_state.messages = []

            st.rerun()

    with col2:

        st.download_button(
            "💾 Export Chat",
            data="\n\n".join(
                [
                    f"{m['role'].upper()}:\n{m['content']}"
                    for m in st.session_state.messages
                ]
            ),
            file_name="chat_history.txt",
            use_container_width=True
        )