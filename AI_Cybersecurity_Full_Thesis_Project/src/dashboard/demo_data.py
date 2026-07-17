import pandas as pd

def load_demo_metrics():
    return {
        "total_threats": 1250,
        "active_alerts": 74,
        "high_risk": 29,
        "avg_confidence": 96.8,
        "accuracy": 98.1,
        "precision": 0.98,
        "recall": 0.98,
        "f1": 0.98
    }

def load_forecast_data():
    return pd.DataFrame({
        "Threat Type": ["Phishing", "Malware", "Intrusion", "Botnet", "Deepfake"],
        "Current Incidents": [420, 310, 280, 180, 60],
        "Predicted Incidents": [530, 380, 350, 240, 95]
    })

def load_feature_importance():
    return pd.DataFrame({
        "Feature": [
            "URL Length", "Domain Age", "Special Characters",
            "IP Reputation Score", "SSL Certificate Validity",
            "Email Keyword Frequency", "Threat Actor Indicator"
        ],
        "SHAP Value": [0.42, 0.31, 0.25, 0.18, 0.12, 0.10, 0.08]
    })
