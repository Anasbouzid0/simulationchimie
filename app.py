from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Suivi d'une transformation chimique — 1BAC SE",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Mise en page plein écran épurée pour la projection en classe et l'usage sur mobile
st.markdown(
    """
    <style>
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header { visibility: hidden; }
        .block-container {
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            padding-left: 0.8rem;
            padding-right: 0.8rem;
            max-width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_file = Path(__file__).parent / "simulation.html"

if not html_file.exists():
    st.error("Le fichier 'simulation.html' est introuvable dans le répertoire de l'application.")
else:
    html_content = html_file.read_text(encoding="utf-8")
    components.html(html_content, height=900, scrolling=True)
