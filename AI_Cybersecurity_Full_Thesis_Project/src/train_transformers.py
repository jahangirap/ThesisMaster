"""
BERT/mBERT phishing detection prototype.

For full training, install transformers and provide a labeled text dataset:
columns: text,label
"""
from dataclasses import dataclass

@dataclass
class TransformerModelConfig:
    model_name: str
    max_length: int = 128
    num_labels: int = 2

BERT_CONFIG = TransformerModelConfig("bert-base-uncased")
MBERT_CONFIG = TransformerModelConfig("bert-base-multilingual-cased")

def describe_transformer_usage():
    return {
        "BERT": "Used for English phishing and cybersecurity text classification",
        "mBERT": "Used for Bangla-English multilingual phishing and threat detection",
        "Input": "Email, SMS, URL context, or threat intelligence text",
        "Output": "Threat class and confidence score"
    }

if __name__ == "__main__":
    print(describe_transformer_usage())
