from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Suivi d'une transformation chimique — 1BAC SE",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Suppression complète des marges et barres Streamlit pour un affichage plein écran réel
st.markdown(
    """
    <style>
        html, body,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"],
        .block-container {
            margin: 0 !important;
            padding: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            max-width: 100vw !important;
            overflow: hidden !important;
            background: #EEF2F6 !important;
        }
        #MainMenu,
        footer,
        header,
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"] {
            display: none !important;
        }
        iframe {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            display: block !important;
            z-index: 9999 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_file = Path(__file__).parent / "simulation.html"

if not html_file.exists():
    st.error("Le fichier 'simulation.html' est introuvable dans le répertoire du projet.")
else:
    html_content = html_file.read_text(encoding="utf-8")
    components.html(html_content, height=900, scrolling=False)
