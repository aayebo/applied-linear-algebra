from pathlib import Path
import pandas as pd
p = Path(__file__).resolve().parents[1]
df = pd.read_csv(p / "data/biomarkers.csv")
assert df.id.is_unique
X = df[["pressure", "marker"]].to_numpy()
print(X.shape)
print(df[["pressure", "marker"]].mean())
