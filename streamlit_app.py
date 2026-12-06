import streamlit as st

st.set_page_config(
    page_title="Wildlife Park Explorer",
    page_icon="🦌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

pages = {
    "Explore": [
        st.Page("app_pages/home.py", title="Home", icon=":material/home:", default=True),
        st.Page(
            "app_pages/bird_explorer.py",
            title="Bird Explorer",
            icon=":material/flutter_dash:",
        ),
        st.Page(
            "app_pages/mammal_explorer.py",
            title="Mammal Explorer",
            icon=":material/pets:",
        ),
    ],
}

navigation = st.navigation(pages, position="top")
navigation.run()
