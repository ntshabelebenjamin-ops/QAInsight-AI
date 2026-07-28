
import streamlit as st

# Configure the page
st.set_page_config(
    page_title="QAInsight AI",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 QAInsight AI")

# Subtitle
st.subheader("From Quality Indicators to Insightful, Impact-Driven Decisions")

# Welcome message
st.success("Welcome to QAInsight AI!")

st.write("""
This application demonstrates how Artificial Intelligence,
Strategic Data, and Student Voice can support
Quality Assurance in Higher Education.
""")

st.markdown("---")

st.header("Quality Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Pass Rate", "82%")
col2.metric("Student Satisfaction", "4.1 / 5")
col3.metric("Graduation Rate", "76%")
