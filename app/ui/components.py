import streamlit as st


def page_title(title, subtitle=""):
    st.title(title)

    if subtitle:
        st.caption(subtitle)

    st.divider()


def metric_card(title, value, delta=None):

    st.metric(
        label=title,
        value=value,
        delta=delta
    )


def success_box(message):
    st.success(message)


def warning_box(message):
    st.warning(message)


def error_box(message):
    st.error(message)


def info_box(message):
    st.info(message)


def status_card(title, status):

    if status:

        st.success(f"✅ {title}")

    else:

        st.error(f"❌ {title}")


def section(title):

    st.subheader(title)

    st.divider()


def empty_page(message):

    st.info(message)


def loading(message="Loading..."):

    return st.spinner(message)


def document_card(filename, department, uploader):

    with st.container(border=True):

        st.write(f"### 📄 {filename}")

        c1, c2 = st.columns(2)

        with c1:

            st.write(f"**Department:** {department}")

        with c2:

            st.write(f"**Uploaded By:** {uploader}")