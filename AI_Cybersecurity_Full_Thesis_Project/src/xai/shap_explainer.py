import pandas as pd

def demo_shap_importance():
    return pd.DataFrame({
        "Feature": [
            "URL Length", "Domain Age", "Special Characters",
            "IP Reputation Score", "SSL Certificate Validity",
            "Email Keyword Frequency", "Threat Actor Indicator"
        ],
        "SHAP Value": [0.42, 0.31, 0.25, 0.18, 0.12, 0.10, 0.08]
    })

def explain_shap_text():
    return (
        "SHAP analysis indicates that URL length, domain age, special character count, "
        "IP reputation score, and SSL certificate validity contribute most strongly "
        "to phishing and cyber threat classification."
    )
