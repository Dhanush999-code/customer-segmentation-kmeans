import streamlit as st

st.set_page_config(page_title="Customer Intelligence", page_icon="◆", layout="wide", initial_sidebar_state="expanded")

from src import theme
from src.data import load_customers, load_model
from src.segments import build_profiles
from views import overview, segments, predict, explorer, insights

theme.inject()
PAGES = {"Overview": overview, "Customer Segments": segments, "Customer Prediction": predict,
         "Customer Explorer": explorer, "Business Insights": insights}

with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-logo"></div><div><div class="brand-name">Customer Intelligence</div>'
                '<div class="brand-sub">K-Means segmentation</div></div></div>', unsafe_allow_html=True)
    page = st.radio("Navigation", list(PAGES), label_visibility="collapsed")
    st.markdown('<p class="brand-sub" style="margin-top:2rem">Model: KMeans, k=5<br>Features: income, spending score<br>No scaling (as trained)</p>', unsafe_allow_html=True)

try:
    load_model()
    df = load_customers()
    prof = build_profiles(df)
except Exception as e:
    st.error(f"Could not start the dashboard: {e}")
    st.stop()

PAGES[page].render(df, prof)
