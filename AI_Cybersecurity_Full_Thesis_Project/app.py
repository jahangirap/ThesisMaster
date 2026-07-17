import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from src.dashboard.auth import login_box
from src.dashboard.demo_data import load_demo_metrics, load_forecast_data, load_feature_importance
from src.dashboard.pages import render_home, render_monitoring, render_prediction, render_explainability, render_reports
from src.prediction.threat_forecasting import demo_forecast_table
from src.prediction.threat_forecasting import forecast_threats
from src.train_lstm import build_lstm_description


st.set_page_config(
    page_title="AI Cybersecurity Framework",
    page_icon="🛡️",
    layout="wide"
   
)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    login_box()
    st.stop()

st.sidebar.title("🛡️ AI Cybersecurity")
page = st.sidebar.radio(
    "Navigation",
    ["Home Dashboard", "Threat Monitoring", "Threat Prediction", "Explainability","Threat Forecasting","Threat Forecasting1","LSTM Architecture", "Reports"]
)

if st.sidebar.button("Logout"):
    st.session_state.authenticated = False
    st.rerun()

metrics = load_demo_metrics()
forecast_df = load_forecast_data()
feature_df = load_feature_importance()

if page == "Home Dashboard":
    render_home(metrics, forecast_df)
elif page == "Threat Monitoring":
    render_monitoring(metrics)
elif page == "Threat Prediction":
    render_prediction(forecast_df)
elif page == "Explainability":
    render_explainability(feature_df)
elif page == "Reports":
    render_reports()
elif page == "Threat Forecasting":
    st.title("📈 Threat Forecasting")

    forecast_data =demo_forecast_table()

    st.dataframe(forecast_data, width="stretch")

    fig = px.bar(
        forecast_data,
        x="Threat Type",
        y=["Current Incidents", "Predicted Incidents"],
        barmode="group",
        title="Future Cyber Threat Forecast"
    )
    st.plotly_chart(fig, width="stretch")
    
elif page == "Threat Forecasting1":

    st.title("📈 Threat Forecasting1")

    history_df = pd.DataFrame({
        "day": [1, 2, 3, 4, 5],
        "phishing": [100, 120, 140, 160, 180],
        "malware": [80, 90, 100, 110, 120],
        "intrusion": [50, 55, 60, 65, 70],
        "botnet": [30, 35, 40, 45, 50],
        "deepfake": [10, 12, 15, 18, 20]
    })

    forecast_result = forecast_threats(history_df, periods=7)

    st.subheader("7-Day Threat Forecast")
    st.dataframe(forecast_result, width="stretch")

    chart_df = forecast_result.copy()
    chart_df["Day"] = range(1, len(chart_df) + 1)

    fig = px.line(
        chart_df,
        x="Day",
        y=["phishing", "malware", "intrusion", "botnet", "deepfake"],
        markers=True,
        title="Predicted Cyber Threat Trends"
    )

    st.plotly_chart(fig, width="stretch")

elif page == "LSTM Architecture":

    st.title("🧠 LSTM Architecture")

    architecture = build_lstm_description()

    for layer, description in architecture.items():
        st.write(f"**{layer}**")
        st.write(description)
        st.write("---")
