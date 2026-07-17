import pandas as pd
from pathlib import Path
import joblib

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report
from xgboost import XGBClassifier

from src.preprocessing import clean_dataset, split_and_scale

DATA_PATH = "data/demo_cybersecurity_dataset.csv"
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

def evaluate_model(name, model, X_test, y_test):
    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else pred
    return {
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred),
        "Recall": recall_score(y_test, pred),
        "F1": f1_score(y_test, pred),
        "ROC_AUC": roc_auc_score(y_test, prob)
    }

def main():
    df = pd.read_csv(DATA_PATH)
    df = clean_dataset(df)
    X_train, X_test, y_train, y_test, scaler = split_and_scale(df)

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "SVM": SVC(kernel="rbf", probability=True, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
        "XGBoost": XGBClassifier(n_estimators=200, learning_rate=0.1, eval_metric="logloss", random_state=42)
    }

    results = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        results.append(evaluate_model(name, model, X_test, y_test))
        joblib.dump(model, MODEL_DIR / f"{name.replace(' ', '_').lower()}.pkl")

    joblib.dump(scaler, MODEL_DIR / "scaler.pkl")
    pd.DataFrame(results).to_csv("reports/ml_model_results.csv", index=False)
    print(pd.DataFrame(results))

if __name__ == "__main__":
    main()
