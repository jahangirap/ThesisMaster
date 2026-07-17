import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split

def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df = df.fillna(0)
    return df

def encode_labels(df: pd.DataFrame, label_col: str = "label"):
    encoder = LabelEncoder()
    df[label_col] = encoder.fit_transform(df[label_col])
    return df, encoder

def split_and_scale(df: pd.DataFrame, label_col: str = "label", test_size: float = 0.2):
    X = df.drop(columns=[label_col])
    y = df[label_col]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler
