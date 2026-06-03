# app.py
import streamlit as st
from utils.helpers import load_css, init_session_state
from modules import (
    home, data_driven, payoff, ev_eol, 
    uncertainty, distribution, utility, montecarlo, recommendation
)

# Page Configuration
st.set_page_config(
    page_title="Decision Support System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize
load_css()
init_session_state()

# Sidebar Navigation
st.sidebar.markdown("### 🧭 Navigasi")
page = st.sidebar.radio(
    "Pilih Modul",
    [
        "🏠 Beranda",
        "📊 Data Driven DSS",
        "📋 Payoff Table",
        "💰 EV & EOL",
        "🎯 Uncertainty",
        "📈 Distribusi",
        "⚖ Fungsi Utilitas",
        "🎲 Monte Carlo",
        "🏆 Rekomendasi"
    ],
    label_visibility="collapsed"
)

# Routing
st.sidebar.markdown("---")

if page == "🏠 Beranda":
    home.render()
elif page == "📊 Data Driven DSS":
    data_driven.render()
elif page == "📋 Payoff Table":
    payoff.render()
elif page == "💰 EV & EOL":
    ev_eol.render()
elif page == "🎯 Uncertainty":
    uncertainty.render()
elif page == "📈 Distribusi":
    distribution.render()
elif page == "⚖ Fungsi Utilitas":
    utility.render()
elif page == "🎲 Monte Carlo":
    montecarlo.render()
elif page == "🏆 Rekomendasi":
    recommendation.render()