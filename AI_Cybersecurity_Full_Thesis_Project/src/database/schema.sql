CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT,
    role TEXT,
    password_hash TEXT
);

CREATE TABLE IF NOT EXISTS threat_logs (
    threat_id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_type TEXT,
    severity_level TEXT,
    detection_time TEXT,
    source_type TEXT,
    status TEXT
);

CREATE TABLE IF NOT EXISTS detection_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_id INTEGER,
    model_name TEXT,
    prediction TEXT,
    confidence_score REAL,
    detection_time TEXT,
    FOREIGN KEY (threat_id) REFERENCES threat_logs(threat_id)
);

CREATE TABLE IF NOT EXISTS threat_predictions (
    prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_id INTEGER,
    threat_category TEXT,
    risk_score REAL,
    forecast_date TEXT,
    prediction_status TEXT,
    FOREIGN KEY (threat_id) REFERENCES threat_logs(threat_id)
);

CREATE TABLE IF NOT EXISTS threat_intelligence (
    intelligence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    threat_actor TEXT,
    ioc_details TEXT,
    reputation_score REAL,
    source_platform TEXT,
    last_update TEXT
);

CREATE TABLE IF NOT EXISTS xai_explanations (
    explain_id INTEGER PRIMARY KEY AUTOINCREMENT,
    result_id INTEGER,
    shap_value REAL,
    lime_output TEXT,
    feature_rank TEXT,
    generated_time TEXT,
    FOREIGN KEY (result_id) REFERENCES detection_results(result_id)
);

CREATE TABLE IF NOT EXISTS user_feedback (
    feedback_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    comments TEXT,
    rating INTEGER,
    timestamp TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
