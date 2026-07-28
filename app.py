import streamlit as st

# Page configuration
st.set_page_config(
    page_title="QAInsight AI",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("📊 QAInsight AI")
st.subheader("From Quality Indicators to Insightful, Impact-Driven Decisions")

st.markdown("---")

# Dashboard Title
st.header("Institutional Quality Dashboard")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Pass Rate", "82%", "+2%")

with col2:
    st.metric("Graduation Rate", "76%", "+1.5%")

with col3:
    st.metric("Student Satisfaction", "4.1 / 5", "+0.3")

with col4:
    st.metric("Students at Risk", "423", "-18")

st.markdown("---")

st.write("### About this Dashboard")

st.write("""
This dashboard demonstrates how strategic data and Artificial Intelligence
can support evidence-based Quality Assurance in Higher Education.

The data displayed is simulated for demonstration purposes.
""")
