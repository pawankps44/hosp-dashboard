import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("Hospital Admissions Dashboard")

df = pd.read_csv("dashboard_df.csv")

df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Admissions"] = pd.to_numeric(df["Admissions"], errors="coerce")
df = df.dropna(subset=["Year", "Parent", "Label", "Admissions"])
df = df[df["Admissions"] > 0]
df["Year"] = df["Year"].astype(int)

available_years = sorted(df["Year"].unique())

year = st.selectbox("Select Year", available_years, index=len(available_years)-1)

min_adm = st.slider("Minimum Admissions Threshold", 0, 50000, 100)

filtered = df[
    (df["Year"] == year) &
    (df["Admissions"] >= min_adm)
].copy()

st.subheader("Hierarchical Treemap")

if filtered.empty or filtered["Admissions"].sum() == 0:
    st.warning("No valid admissions data available for this year.")
else:
    fig = px.treemap(
        filtered,
        path=["Parent", "Label"],
        values="Admissions",
        color="Admissions",
        color_continuous_scale="Blues"
    )

    fig.update_layout(height=650)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Long-Term Admission Trends")
st.image("heatmap.png", use_container_width=True)
