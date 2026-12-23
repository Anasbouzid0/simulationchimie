import pathlib
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Suivi d'une transformation chimique — 1BAC SE",
    page_icon="🧪",
    layout="wide",
)

# Réduire les marges de Streamlit pour un affichage plein écran propre
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.8rem;
            padding-bottom: 0.5rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = pathlib.Path(__file__).parent / "simulation.html"
html_code = html_path.read_text(encoding="utf-8")

components.html(html_code, height=880, scrolling=True)
