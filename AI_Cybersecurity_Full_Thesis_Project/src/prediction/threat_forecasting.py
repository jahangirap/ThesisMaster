import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_threats(history_df: pd.DataFrame, periods: int = 7):
    """
    history_df columns: day, phishing, malware, intrusion, botnet, deepfake
    """
    future = {}
    x = np.arange(len(history_df)).reshape(-1, 1)
    x_future = np.arange(len(history_df), len(history_df) + periods).reshape(-1, 1)
    for col in history_df.columns:
        if col == "day":
            continue
        model = LinearRegression()
        model.fit(x, history_df[col])
        future[col] = model.predict(x_future).round().astype(int)
    return pd.DataFrame(future)

def demo_forecast_table():
    return pd.DataFrame({
        "Threat Type": ["Phishing", "Malware", "Intrusion", "Botnet", "Deepfake"],
        "Current Incidents": [420, 310, 280, 180, 60],
        "Predicted Incidents": [530, 380, 350, 240, 95]
    })
