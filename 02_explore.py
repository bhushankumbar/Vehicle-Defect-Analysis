import pandas as pd, os

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "complaints_2020_2026.csv"),
                 dtype=str, low_memory=False)

print(df.shape)
print("Duplicate rows:", df.duplicated().sum())
print("\nMissing values (top 10):")
print(df.isna().sum().sort_values(ascending=False).head(10))

df["LDATE"] = pd.to_datetime(df["LDATE"], format="%Y%m%d", errors="coerce")
print("\nBad dates:", df["LDATE"].isna().sum())
print("Date range:", df["LDATE"].min(), "to", df["LDATE"].max())

print("\nTop 10 makes:")
print(df["MAKETXT"].value_counts().head(10))
print("\nTop 10 components:")
print(df["COMPDESC"].value_counts().head(10))
print("\nCrash counts:")
print(df["CRASH"].value_counts())
print("\nFire counts:")
print(df["FIRE"].value_counts())