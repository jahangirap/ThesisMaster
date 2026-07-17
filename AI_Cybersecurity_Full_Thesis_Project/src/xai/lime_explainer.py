def demo_lime_explanation():
    return {
        "input_message": "Your account has been suspended. Click this link immediately to verify your login details.",
        "prediction": "Phishing Attack",
        "confidence": "96%",
        "features": [
            ("account suspended", 0.31),
            ("click this link", 0.28),
            ("verify login details", 0.24),
            ("urgency indicator", 0.18),
            ("suspicious URL pattern", 0.16),
            ("trusted sender absence", 0.12)
        ]
    }
