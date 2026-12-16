"""
小六华文环游大冒险 · P6 Chinese World Adventure (Streamlit wrapper)

The game itself lives in game.html (a canvas side-scroller). This file fills it with the
questions from data.py (with pinyin) and shows it full-width.

Run locally:  streamlit run app.py
"""
import streamlit as st

from game_data import game_html

st.set_page_config(page_title="小六华文环游大冒险 · P6 Chinese World Adventure", page_icon="⚔️",
                   layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
.stApp { background: #1b1f3b; }
.block-container { padding: .4rem .4rem 0 .4rem !important; max-width: 1120px; }
iframe { border: none; border-radius: 14px; }
</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def page():
    return game_html()


if hasattr(st, "iframe"):
    st.iframe(page(), height=730)
else:  # older Streamlit
    import streamlit.components.v1 as components
    components.html(page(), height=730, scrolling=False)
