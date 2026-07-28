import streamlit as st
import pandas as pd

# --------------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------------

st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------------
# LOAD DATA
# --------------------------------------------------------

df = pd.read_csv("data/students.csv")

# --------------------------------------------------------
# QUALITY INDICATORS
# --------------------------------------------------------

total_students = len(df)

pass_rate = round((df["AssessmentAverage"] >= 50).mean() * 100, 1)

avg_attendance = round(df["Attendance"].mean(), 1)

avg_satisfaction = round(df["Satisfaction"].mean(), 1)

high_risk = (df["RiskLevel"] == "High").sum()

avg_feedback = round(df["FeedbackDays"].mean(), 1)

avg_epistemic = round(df["EpistemicAccess"].mean(), 1)

# --------------------------------------------------------
# TITLE
# --------------------------------------------------------

st.title("📊 Executive Quality Assurance Dashboard")

st.write(
"""
This dashboard provides an executive overview of institutional quality
using simulated data from Sefako Makgatho Health Sciences University.
"""
)

st.markdown("---")

# --------------------------------------------------------
# KPI CARDS
# --------------------------------------------------------

col1,col2,col3 = st.columns(3)

col1.metric("Students", total_students)

col2.metric("Pass Rate", f"{pass_rate}%")

col3.metric("High Risk Students", high_risk)

col4,col5,col6 = st.columns(3)

col4.metric("Attendance", f"{avg_attendance}%")

col5.metric("Student Satisfaction", f"{avg_satisfaction}/5")

col6.metric("Epistemic Access", f"{avg_epistemic}/100")

st.markdown("---")

# --------------------------------------------------------
# SCHOOL PERFORMANCE
# --------------------------------------------------------

st.subheader("School Performance")

school_summary = (

    df.groupby("School")

    .agg(

        Students=("StudentID","count"),

        PassRate=("AssessmentAverage",lambda x:(x>=50).mean()*100),

        Attendance=("Attendance","mean"),

        Satisfaction=("Satisfaction","mean"),

        EpistemicAccess=("EpistemicAccess","mean")

    )

    .round(1)

)

st.dataframe(
    school_summary,
    use_container_width=True
)

# --------------------------------------------------------
# RISK DISTRIBUTION
# --------------------------------------------------------

st.subheader("Student Risk Distribution")

risk_summary = df["RiskLevel"].value_counts()

st.bar_chart(risk_summary)

# --------------------------------------------------------
# STUDENT VOICE
# --------------------------------------------------------

st.subheader("Recent Student Voice")

for comment in df["Comment"].head(10):

    st.write("•",comment)

# --------------------------------------------------------
# AI INSIGHTS
# --------------------------------------------------------

st.markdown("---")

st.subheader("AI Executive Insights")

if st.button("Generate Executive Insights"):

    st.success("Analysis Completed")

    st.markdown(f"""
### Institutional Summary

- Total Students: **{total_students}**

- Pass Rate: **{pass_rate}%**

- High Risk Students: **{high_risk}**

- Average Satisfaction: **{avg_satisfaction}/5**

- Average Feedback Turnaround: **{avg_feedback} days**

- Epistemic Access Index: **{avg_epistemic}/100**

### Priority Recommendations

✅ Reduce assessment turnaround time.

✅ Strengthen academic support for high-risk students.

✅ Improve LMS engagement.

✅ Increase tutor support.

✅ Continue monitoring Epistemic Access across Schools.

✅ Use student voice to guide quality enhancement initiatives.
""")
