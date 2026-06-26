# code/check_evidence.py

import pandas as pd

df = pd.read_csv("dataset/evidence_requirements.csv")

print(df.columns.tolist())
print()
print(df.head())