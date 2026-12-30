import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Tracker", layout="wide")
st.title("Student Tracker")

df = pd.read_excel("student_tracker_sample_100.xlsx", sheet_name="Students")
df["Status"] = df["Progress"].map(
    lambda p: "" if pd.isna(p) else "Completed" if p >= 1 else "In Progress" if p > 0 else "Not Started"
)

course = st.selectbox("Course", ["All"] + sorted(df["Course"].dropna().unique()))
if course != "All":
    df = df[df["Course"] == course]

name = st.text_input("Search student name")
if name:
    df = df[df["Student Name"].str.contains(name, case=False, na=False, regex=False)]

df["Progress"] = df["Progress"] * 100
df["Enrollment Date"] = df["Enrollment Date"].dt.date

st.metric("Total students", len(df))
st.dataframe(
    df,
    hide_index=True,
    column_config={"Progress": st.column_config.ProgressColumn(min_value=0, max_value=100, format="%d%%")},
)
