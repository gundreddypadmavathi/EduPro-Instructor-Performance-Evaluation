import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="EduPro Dashboard",
    layout="wide"
)
@st.cache_data
def load_data():
    return pd.read_csv("EduPro_Cleaned.csv")

df = load_data()
st.title("📚 EduPro Instructor Performance Dashboard")

st.markdown(
"""
Interactive dashboard for evaluating
teacher performance and course quality.
"""
)
st.sidebar.header("Filters")
expertise = st.sidebar.multiselect(
    "Expertise",
    options=sorted(df["Expertise"].unique()),
    default=sorted(df["Expertise"].unique())
)
category = st.sidebar.multiselect(
    "Course Category",
    options=sorted(df["CourseCategory"].unique()),
    default=sorted(df["CourseCategory"].unique())
)
level = st.sidebar.multiselect(
    "Course Level",
    options=sorted(df["CourseLevel"].unique()),
    default=sorted(df["CourseLevel"].unique())
)
rating = st.sidebar.slider(
    "Teacher Rating",
    float(df["TeacherRating"].min()),
    float(df["TeacherRating"].max()),
    (
        float(df["TeacherRating"].min()),
        float(df["TeacherRating"].max())
    )
)
filtered = df[
(df["Expertise"].isin(expertise)) &
(df["CourseCategory"].isin(category)) &
(df["CourseLevel"].isin(level)) &
(df["TeacherRating"].between(rating[0],rating[1]))
]
col1,col2,col3,col4 = st.columns(4)
col1.metric(
"Teachers",
filtered["TeacherID"].nunique()
)
col2.metric(
"Courses",
filtered["CourseID"].nunique()
)
col3.metric(
"Avg Teacher Rating",
round(filtered["TeacherRating"].mean(),2)
)
col4.metric(
"Revenue",
f"${filtered['Amount'].sum():,.0f}"
)
fig = px.histogram(
filtered,
x="TeacherRating",
title="Teacher Rating Distribution"
)

st.plotly_chart(fig,use_container_width=True)
fig = px.scatter(
filtered,
x="YearsOfExperience",
y="TeacherRating",
color="Expertise",
hover_name="TeacherName"
)

st.plotly_chart(fig,use_container_width=True)
fig = px.box(
filtered,
x="CourseCategory",
y="CourseRating",
color="CourseCategory"
)

st.plotly_chart(fig,use_container_width=True)
expert = filtered.groupby(
"Expertise"
)[
["TeacherRating","CourseRating"]
].mean().reset_index()

fig = px.bar(
expert,
x="Expertise",
y="TeacherRating"
)

st.plotly_chart(fig,use_container_width=True)
rev = filtered.groupby(
"CourseCategory"
)["Amount"].sum().reset_index()

fig = px.bar(
rev,
x="CourseCategory",
y="Amount"
)

st.plotly_chart(fig,use_container_width=True)
top = filtered.groupby(
"TeacherName"
)["TeacherRating"]\
.mean()\
.sort_values(ascending=False)\
.head(10)\
.reset_index()

fig = px.bar(
top,
x="TeacherName",
y="TeacherRating"
)

st.plotly_chart(fig,use_container_width=True)
corr = filtered.select_dtypes("number").corr()

fig = px.imshow(
corr,
text_auto=True,
title="Correlation Heatmap"
)

st.plotly_chart(fig,use_container_width=True)
st.subheader("Filtered Dataset")

st.dataframe(filtered)
csv = filtered.to_csv(index=False)

st.download_button(
"Download CSV",
csv,
"Filtered_Data.csv",
"text/csv"
)
