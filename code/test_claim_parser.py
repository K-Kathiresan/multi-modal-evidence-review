import pandas as pd

from claim_parser import parse_claim

df = pd.read_csv("dataset/claims.csv")

claim_text = df.iloc[0]["user_claim"]

result = parse_claim(claim_text)

print(result)