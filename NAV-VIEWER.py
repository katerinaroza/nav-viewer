
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="NAV Viewer", layout="wide")
st.title("NAV Performance Viewer")

uploaded_file = st.file_uploader("Upload your NAV CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=["Date"])
    df = df.sort_values("Date")
    
    st.subheader("Preview")
    st.dataframe(df.head())

    # Basic checks
    st.subheader("Data Quality Checks")
    issues = []
    if df["Date"].duplicated().any():
        issues.append("Duplicate dates found.")
    if df.isnull().values.any():
        issues.append("Missing values detected.")
    if (df.select_dtypes(include=[np.number]) < 0).any().any():
        issues.append("Negative NAV values found.")
    if not df["Date"].is_monotonic_increasing:
        issues.append("Dates are not sorted.")

    if issues:
        for msg in issues:
            st.warning(msg)
    else:
        st.success("Data looks clean.")

    nav_cols = [col for col in df.columns if col != "Date"]
    selection = st.multiselect("Choose portfolios to display", nav_cols, default=nav_cols[:2])

    for col in selection:
        st.markdown(f"### {col}")
        nav = df[col]
        returns = nav.pct_change()
        cum_return = (1 + returns).cumprod() - 1
        rolling_max = nav.cummax()
        drawdown = (nav - rolling_max) / rolling_max
        max_dd = drawdown.min()
        vol = returns.std() * np.sqrt(252)

        st.metric("Max Drawdown", f"{max_dd:.2%}")
        st.metric("Volatility (ann.)", f"{vol:.2%}")

        fig_nav = go.Figure()
        fig_nav.add_trace(go.Scatter(x=df["Date"], y=nav, name="NAV"))
        fig_nav.add_trace(go.Scatter(x=df["Date"], y=rolling_max, name="Rolling Max", line=dict(dash="dot")))
        fig_nav.update_layout(title="NAV + Rolling Max", margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig_nav, use_container_width=True)

        fig_cum = go.Figure()
        fig_cum.add_trace(go.Scatter(x=df["Date"], y=cum_return, name="Cumulative Return"))
        fig_cum.update_layout(title="Cumulative Return", margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig_cum, use_container_width=True)
