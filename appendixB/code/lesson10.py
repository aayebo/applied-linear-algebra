import pandas as pd
from pathlib import Path
p = Path("data/biomarkers.csv")
df = pd.read_csv(p)
print(df.head())
print(df.dtypes)
print(df.isna().sum())
