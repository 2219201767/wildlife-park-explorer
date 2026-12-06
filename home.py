import streamlit as st


st.title("🦌 Wildlife Park Explorer")
st.subheader("Find National Park System places that match your wildlife interests")

st.write(
    "The National Park System is more than traditional national parks. "
    "It also includes seashores, recreation areas, monuments, historic sites, "
    "and many other places where visitors can experience wildlife."
)

st.info(
    "Start with **🐦 Birdwatcher's Guide** in the sidebar. "
    "The mammal and trip-planning pages will be added by the other group members."
)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### 🐦 Birdwatcher's Guide")
    st.write("Compare bird checklist richness, visitation, and park types.")
with col2:
    st.markdown("### 🦌 Mammal Explorer")
    st.write("Explore mammal-related information across park units.")
with col3:
    st.markdown("### 🗺️ Plan a Wildlife Trip")
    st.write("Filter locations by practical travel preferences.")

st.link_button(
    "View the Park Atlas dataset",
    "https://github.com/kirkwood-justin/park-atlas-data",
)
