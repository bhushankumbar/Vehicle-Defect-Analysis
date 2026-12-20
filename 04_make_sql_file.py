import pandas as pd, os

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "complaints_clean.csv"),
                 dtype=str, low_memory=False)

keep = ["CMPLID","ODINO","MFR_NAME","MAKETXT","MODELTXT","MODEL_YEAR","COMPONENT",
        "COMPDESC","CRASH","FIRE","INJURED","DEATHS","MEDICAL_ATTN","VEHICLES_TOWED_YN",
        "MILES","MILEAGE_BAND","CMPL_TYPE","FUEL_TYPE","DRIVE_TRAIN","STATE",
        "FAILDATE","LDATE","RECEIVED_YEAR","RECEIVED_MONTH","SERIOUS"]
df = df[keep].copy()

df["SERIOUS"] = (df["SERIOUS"] == "True").astype(int)
df["MODEL_YEAR"] = pd.to_numeric(df["MODEL_YEAR"], errors="coerce").astype("Int64")
df["MILES"] = pd.to_numeric(df["MILES"], errors="coerce").astype("Int64")
df["INJURED"] = pd.to_numeric(df["INJURED"], errors="coerce").astype("Int64")
df["DEATHS"] = pd.to_numeric(df["DEATHS"], errors="coerce").astype("Int64")

out = os.path.join(folder, "complaints_sql.csv")
df.to_csv(out, index=False, na_rep="\\N")
print("Saved:", out, df.shape)
print(df.head(3).T)