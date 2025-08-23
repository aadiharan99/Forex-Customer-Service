import streamlit as st
from crew_orchestrator import ForexCustomerServiceCrew
import json

st.set_page_config(page_title="Forex Customer Service", page_icon="💱", layout="wide", initial_sidebar_state="collapsed")
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

st.title("💱 Forex Customer Service Assistant")
st.write("Welcome! Enter your forex-related query and preferences below. Our multiagent system will provide a personalized, context-aware solution using real-time data and the latest information.")

with st.form("forex_query_form"):
    query = st.text_input("Your Forex Query", placeholder="e.g., What is the current EUR/USD rate?")
    pair = st.text_input("Currency Pair", placeholder="e.g., EURUSD")
    background = st.text_area("Your Background", placeholder="e.g., Retail trader, beginner, etc.")
    preferences = st.text_area("Preferences", placeholder="e.g., Prefer concise answers, want risk analysis, etc.")
    submit = st.form_submit_button("Get Solution")

if submit and query and pair:
    user_input = {
        "query": query.strip(),
        "pair": pair.strip().upper(),
        "background": background.strip(),
        "preferences": preferences.strip()
    }
    with st.spinner("Generating your personalized forex solution..."):
        crew_instance = ForexCustomerServiceCrew()
        result = crew_instance.crew().kickoff(user_input)
    st.success("Solution Generated!")
    st.markdown("### Your Personalized Forex Solution")
    st.markdown(result, unsafe_allow_html=True)
else:
    st.info("Please enter your forex query and currency pair to get started.")
