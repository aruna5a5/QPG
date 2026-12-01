
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Q-PIPE GUARD",
    layout="wide"
)

st.title("Q-PIPE GUARD")
st.subheader(
    "Hybrid Quantum-AI Pipeline Integrity Intelligence"
)

df = pd.DataFrame({
    "Segment": ["P001", "P002", "P003", "P004"],
    "Pressure": [50, 55, 60, 52],
    "Hydrogen": [5, 10, 15, 8],
    "Risk": [25, 45, 82, 35]
})

c1, c2, c3 = st.columns(3)

c1.metric("Pipeline segments", len(df))
c2.metric("Highest risk score", df["Risk"].max())
c3.metric(
    "High-risk segments",
    int((df["Risk"] >= 51).sum())
)

st.subheader("Pipeline segment risk")

fig = px.bar(
    df,
    x="Segment",
    y="Risk",
    color="Risk",
    title="Segment-wise risk visualization"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Pipeline data")

st.dataframe(df, use_container_width=True)
