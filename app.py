import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Hospital Admissions Dashboard", layout="wide")

st.title("Hospital Admissions Dashboard")

st.write(
    "This dashboard presents the final heatmap and hierarchical treemap used in the coursework report."
)

# HEATMAP
st.subheader("Long-Term Admission Trends")
st.image("heatmap.png", use_container_width=True)

# TREEMAP
st.subheader("Hierarchical Treemap: Structure and Long-Term Change")

with open("treemap.html", "r", encoding="utf-8") as f:
    treemap_html = f.read()

components.html(treemap_html, height=800, scrolling=True)