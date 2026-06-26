import pandas as pd

df = pd.read_csv("dataset/claims.csv")

print(df.columns.tolist())
print()
print(df.iloc[0].to_dict())