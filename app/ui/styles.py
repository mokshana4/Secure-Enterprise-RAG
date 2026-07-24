import streamlit as st


def load_css():

    st.markdown(
        """
<style>

section[data-testid="stSidebar"]{
    background:#111827;
}

section[data-testid="stSidebar"] *{
    color:white;
}

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
}

div[data-testid="metric-container"]{

    background:#f8fafc;

    border-radius:15px;

    padding:20px;

    border:1px solid #d1d5db;

    box-shadow:0px 2px 8px rgba(0,0,0,0.1);

}

.stButton>button{

    width:100%;

    border-radius:10px;

    height:45px;

    font-weight:bold;

}

.stDownloadButton>button{

    width:100%;

    border-radius:10px;

}

h1,h2,h3{

    color:#1f2937;

}

</style>
""",
        unsafe_allow_html=True,
    )