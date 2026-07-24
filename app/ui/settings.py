import streamlit as st


def settings_page():

    st.title("⚙️ Settings")

    st.write(
        "Configure Enterprise RAG."
    )

    st.divider()

    st.subheader("LLM")

    llm = st.selectbox(

        "LLM Model",

        [

            "mistral-large",

            "mistral-medium",

            "mistral-small"

        ]

    )

    temperature = st.slider(

        "Temperature",

        0.0,

        1.0,

        0.2

    )

    max_tokens = st.slider(

        "Max Tokens",

        100,

        4000,

        1000

    )

    st.divider()

    st.subheader("RAG")

    chunk_size = st.number_input(

        "Chunk Size",

        value=1000

    )

    chunk_overlap = st.number_input(

        "Chunk Overlap",

        value=200

    )

    top_k = st.slider(

        "Top K",

        1,

        10,

        3

    )

    st.divider()

    st.subheader("Security")

    guardrails = st.toggle(

        "Enable Guardrails",

        value=True

    )

    pii = st.toggle(

        "Enable PII Redaction",

        value=True

    )

    audit = st.toggle(

        "Enable Audit Logging",

        value=True

    )

    st.divider()

    st.subheader("Appearance")

    dark = st.toggle(

        "Dark Theme",

        value=False

    )

    wide = st.toggle(

        "Wide Layout",

        value=True

    )

    st.divider()

    if st.button(

        "💾 Save Settings",

        use_container_width=True

    ):

        settings = {

            "llm": llm,

            "temperature": temperature,

            "max_tokens": max_tokens,

            "chunk_size": chunk_size,

            "chunk_overlap": chunk_overlap,

            "top_k": top_k,

            "guardrails": guardrails,

            "pii": pii,

            "audit": audit,

            "dark": dark,

            "wide": wide

        }

        st.success("Settings saved!")

        st.json(settings)