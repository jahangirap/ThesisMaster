import streamlit as st
import plotly.express as px
import pandas as pd

def render_home(metrics, forecast_df):
    st.title("Home Dashboard")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Threats", metrics["total_threats"])
    c2.metric("Active Alerts", metrics["active_alerts"])
    c3.metric("High Risk Alerts", metrics["high_risk"])
    c4.metric("Model Accuracy", f'{metrics["accuracy"]}%')
    st.subheader("Threat Forecast Overview")
    fig = px.bar(forecast_df, x="Threat Type", y=["Current Incidents", "Predicted Incidents"], barmode="group")
    st.plotly_chart(fig, use_container_width=True)

def render_monitoring(metrics):
    st.title("Threat Monitoring Interface")
    st.info("Live threat monitoring demonstration using simulated data.")
    data = pd.DataFrame({
        "Threat ID": [101, 102, 103, 104, 105],
        "Threat Type": ["Phishing", "Malware", "Intrusion", "Botnet", "Deepfake"],
        "Severity": ["High", "Medium", "High", "Medium", "Critical"],
        "Confidence": [96, 92, 94, 89, 98],
        "Status": ["Detected", "Detected", "Investigating", "Detected", "Escalated"]
    })
    st.dataframe(data, use_container_width=True)

def render_prediction(forecast_df):
    st.title("Threat Prediction Dashboard")
    fig = px.line(forecast_df, x="Threat Type", y=["Current Incidents", "Predicted Incidents"], markers=True)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(forecast_df, use_container_width=True)

def render_explainability(feature_df):
    st.title("Explainability Dashboard")
    st.subheader("SHAP Feature Importance")
    fig = px.bar(feature_df.sort_values("SHAP Value"), x="SHAP Value", y="Feature", orientation="h")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("LIME Threat Explanation Example")
    st.code("""
Input Message:
Your account has been suspended. Click this link immediately to verify your login details.

Prediction: Phishing Attack
Confidence: 96%

Top contributing features:
- account suspended: +0.31
- click this link: +0.28
- verify login details: +0.24
- urgency indicator: +0.18
""")

def render_reports():
    st.title("Reports")
    st.write("Generate and export cybersecurity risk reports.")
    if st.button("Generate Demo Report"):
        st.success("Demo report generated successfully.")
