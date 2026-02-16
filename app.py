import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Road Accident Analytics – India",
    page_icon="🚦",
    layout="wide"
)

# Load data
df = pd.read_csv("accident_prediction_india.csv")

# -------------------- TITLE --------------------
st.title("🚦 AI-Based Road Accident Analytics Dashboard – India")
st.markdown("Dataset-driven insights for road safety policy and enforcement")

# -------------------- DATA SUMMARY --------------------
st.header("1. Dataset Summary")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Records", df.shape[0])
c2.metric("Total Variables", df.shape[1])
c3.metric("States Covered", df["State Name"].nunique())
c4.metric("Years Covered", f"{df['Year'].min()} – {df['Year'].max()}")

st.subheader("Dataset Structure")
st.dataframe(pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str)
}))

# -------------------- FILTERS --------------------
st.header("2. Interactive Filters")

col1, col2, col3 = st.columns(3)

with col1:
    state = st.multiselect("State", df["State Name"].unique())
with col2:
    severity = st.multiselect("Accident Severity", df["Accident Severity"].unique())
with col3:
    road_type = st.multiselect("Road Type", df["Road Type"].unique())

filtered_df = df.copy()

if state:
    filtered_df = filtered_df[filtered_df["State Name"].isin(state)]
if severity:
    filtered_df = filtered_df[filtered_df["Accident Severity"].isin(severity)]
if road_type:
    filtered_df = filtered_df[filtered_df["Road Type"].isin(road_type)]

# -------------------- KPIs --------------------
st.header("3. Key Indicators")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Accidents", len(filtered_df))
k2.metric("Total Casualties", filtered_df["Number of Casualties"].sum())
k3.metric("Avg Speed Limit (km/h)", round(filtered_df["Speed Limit (km/h)"].mean(), 1))
k4.metric(
    "Alcohol-related Accidents",
    filtered_df[filtered_df["Alcohol Involvement"] == "Yes"].shape[0]
)

# -------------------- ANALYSIS --------------------
st.header("4. Risk & Severity Analysis")

fig1 = px.histogram(
    filtered_df,
    x="Accident Severity",
    color="Accident Severity",
    title="Accident Severity Distribution"
)
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    filtered_df,
    x="Road Type",
    color="Accident Severity",
    barmode="group",
    title="Road Type vs Accident Severity"
)
st.plotly_chart(fig2, use_container_width=True)

fig3 = px.scatter(
    filtered_df,
    x="Speed Limit (km/h)",
    y="Number of Casualties",
    color="Accident Severity",
    title="Speed Limit vs Casualties"
)
st.plotly_chart(fig3, use_container_width=True)

fig4 = px.histogram(
    filtered_df,
    x="Time of Day",
    color="Accident Severity",
    title="Accidents by Time of Day"
)
st.plotly_chart(fig4, use_container_width=True)

fig5 = px.bar(
    filtered_df,
    x="Alcohol Involvement",
    color="Accident Severity",
    barmode="group",
    title="Alcohol Involvement vs Accident Severity"
)
st.plotly_chart(fig5, use_container_width=True)

fig6 = px.bar(
    filtered_df,
    x="Traffic Control Presence",
    color="Accident Severity",
    barmode="group",
    title="Traffic Control Presence vs Severity"
)
st.plotly_chart(fig6, use_container_width=True)
