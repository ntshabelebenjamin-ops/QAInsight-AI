import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="QAInsight AI",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
df = pd.read_csv("data/students.csv")

# --------------------------------------------------
# CALCULATE QUALITY INDICATORS
# --------------------------------------------------

# Pass Rate
pass_rate = round((df["Assessment"] >= 50).mean() * 100, 1)

# Average Satisfaction
avg_satisfaction = round(df["Satisfaction"].mean(), 1)

# High Risk Students
high_risk = (df["Risk"] == "High").sum()

# Average Feedback Turnaround
avg_feedback = round(df["FeedbackDays"].mean(), 1)

# Average Attendance
avg_attendance = round(df["Attendance"].mean(), 1)

# Average LMS Logins
avg_lms = round(df["LMS_Logins"].mean(), 1)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("📊 QAInsight AI")

st.subheader(
    "From Quality Indicators to Insightful, Impact-Driven Decisions"
)

st.markdown("---")

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

st.header("Institutional Quality Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Pass Rate",
        f"{pass_rate}%"
    )

with col2:
    st.metric(
        "Average Satisfaction",
        avg_satisfaction
    )

with col3:
    st.metric(
        "High Risk Students",
        high_risk
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Average Feedback Days",
        avg_feedback
    )

with col5:
    st.metric(
        "Average Attendance",
        f"{avg_attendance}%"
    )

with col6:
    st.metric(
        "Average LMS Logins",
        avg_lms
    )

st.markdown("---")

# --------------------------------------------------
# FACULTY SUMMARY
# --------------------------------------------------

st.header("Quality Indicators by Faculty")

faculty_summary = (
    df.groupby("Faculty")
      .agg({
          "Assessment":"mean",
          "Attendance":"mean",
          "Satisfaction":"mean"
      })
      .round(1)
)

faculty_summary.columns = [
    "Average Assessment",
    "Average Attendance",
    "Average Satisfaction"
]

st.dataframe(faculty_summary, use_container_width=True)

st.markdown("---")

# --------------------------------------------------
# STUDENT DATA
# --------------------------------------------------

st.header("Simulated Student Dataset")

st.dataframe(df, use_container_width=True)

st.markdown("---")

# --------------------------------------------------
# STUDENT COMMENTS
# --------------------------------------------------

st.header("Student Voice")

for comment in df["Comment"]:
    st.write("•", comment)

st.markdown("---")

# --------------------------------------------------
# AI INSIGHTS
# --------------------------------------------------

st.header("AI Quality Insights")

if st.button("Generate AI Insights"):

    st.success("Analysis Complete")

    st.write("### Key Findings")

    st.write(
        f"""
• Overall pass rate is **{pass_rate}%**.

• There are **{high_risk} high-risk students**.

• Average student satisfaction is **{avg_satisfaction}/5**.

• Average assessment feedback turnaround is **{avg_feedback} days**.

• Average attendance is **{avg_attendance}%**.

• Average LMS engagement is **{avg_lms} logins**.
"""
    )

    st.write("### Recommended Quality Improvement Actions")

    st.write("""
1. Reduce assessment turnaround times.

2. Improve LMS reliability and student engagement.

3. Prioritise support for high-risk students.

4. Increase academic tutoring.

5. Continue collecting student voice to support evidence-based decision making.
""")

st.markdown("---")

st.caption(
    "QAInsight AI | Demonstration using simulated institutional data."
)
