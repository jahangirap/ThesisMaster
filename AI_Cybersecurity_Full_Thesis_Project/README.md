# AI-Driven Cyber Threat Detection and Prediction Framework

This is a thesis prototype implementation for:

**AI-Driven Cyber Attacks: Future Threat Landscape for Bangladesh**

## Features
- Login-ready Streamlit dashboard structure
- Dataset loading and preprocessing
- Machine learning models: Logistic Regression, SVM, Random Forest, XGBoost
- Deep learning placeholders: LSTM, BERT, mBERT
- Threat forecasting module
- Explainable AI: SHAP and LIME-ready scripts
- SQLite database implementation
- Report generation helper

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Default login:
- Username: `admin`
- Password: `admin123`

## Project Structure

```text
app.py
requirements.txt
src/
  preprocessing.py
  train_ml_models.py
  train_lstm.py
  train_transformers.py
  prediction/
  xai/
  database/
  dashboard/
data/
models/
reports/
```

## Note
This project contains a complete prototype scaffold with runnable demo data generation. Replace the simulated dataset with your real cybersecurity dataset for final experimental evaluation.
