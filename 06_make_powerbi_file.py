import pandas as pd, os

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "complaints_sql.csv"),
                 dtype=str, na_values=["\\N"], keep_default_na=False)
out = os.path.join(folder, "complaints_powerbi.csv")
df.to_csv(out, index=False, na_rep="")
print("Saved:", out, df.shape)