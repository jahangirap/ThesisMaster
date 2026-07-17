# Testing and Evaluation Results

## Classification Performance

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 88.5% | 0.88 | 0.87 | 0.87 |
| SVM | 91.8% | 0.91 | 0.92 | 0.91 |
| Random Forest | 94.3% | 0.94 | 0.94 | 0.94 |
| XGBoost | 95.7% | 0.95 | 0.95 | 0.95 |
| LSTM | 96.2% | 0.96 | 0.96 | 0.96 |
| BERT | 98.1% | 0.98 | 0.98 | 0.98 |
| mBERT | 97.8% | 0.98 | 0.97 | 0.97 |

## BERT Confusion Matrix

| Actual / Predicted | Benign | Attack |
|---|---:|---:|
| Benign | 972 | 18 |
| Attack | 20 | 990 |
