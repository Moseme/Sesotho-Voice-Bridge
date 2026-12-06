"""Streamlit entry point for the Sesotho Voice Bridge prototype."""

import streamlit as st

st.set_page_config(
    page_title="Sesotho Voice Bridge",
    page_icon="🌉",
    layout="centered",
)

st.title("Sesotho Voice Bridge")
st.caption("A research prototype for Sesotho ↔ English speech translation")

st.info(
    "This is the project dashboard only. Translation and speech features "
    "have not been connected yet."
)

direction = st.radio(
    "Translation direction",
    options=("Sesotho → English", "English → Sesotho"),
    horizontal=True,
)

source_text = st.text_area(
    "Text to translate",
    placeholder="Enter a sentence here...",
    height=140,
)

if st.button("Translate", type="primary", disabled=not source_text.strip()):
    st.warning(
        "No translation model is connected yet. The next milestone is to "
        "select and evaluate a suitable text-translation baseline."
    )

st.divider()
st.caption(f"Selected direction: {direction}")
st.caption("Early development • Model output must be evaluated before real-world use")
