import numpy as np
import pandas as pd
from pathlib import Path

def generate_demo_dataset(path="data/demo_cybersecurity_dataset.csv", n=3000):
    rng = np.random.default_rng(42)
    url_length = rng.normal(70, 25, n).clip(10, 200)
    domain_age = rng.normal(300, 250, n).clip(0, 2000)
    special_chars = rng.poisson(5, n)
    ip_reputation = rng.random(n)
    ssl_valid = rng.integers(0, 2, n)
    keyword_freq = rng.random(n)
    threat_actor_indicator = rng.random(n)

    score = (
        0.025 * url_length
        - 0.002 * domain_age
        + 0.30 * special_chars
        + 1.5 * (1 - ip_reputation)
        + 0.8 * (1 - ssl_valid)
        + 1.2 * keyword_freq
        + 1.0 * threat_actor_indicator
        + rng.normal(0, 0.8, n)
    )
    label = (score > np.median(score)).astype(int)

    df = pd.DataFrame({
        "url_length": url_length,
        "domain_age": domain_age,
        "special_chars": special_chars,
        "ip_reputation_score": ip_reputation,
        "ssl_certificate_validity": ssl_valid,
        "email_keyword_frequency": keyword_freq,
        "threat_actor_indicator": threat_actor_indicator,
        "label": label
    })
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved demo dataset to {path}")

if __name__ == "__main__":
    generate_demo_dataset()
