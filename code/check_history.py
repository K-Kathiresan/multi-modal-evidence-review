# code/check_history.py

import pandas as pd

df = pd.read_csv("dataset/user_history.csv")

print(df.columns.tolist())
print()
print(df.head())