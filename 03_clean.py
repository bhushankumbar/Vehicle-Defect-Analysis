import pandas as pd, os

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "complaints_2020_2026.csv"),
                 dtype=str, low_memory=False)

print("Rows at start:", len(df))
print("Unique complaints (ODINO):", df["ODINO"].nunique())
print("Product types:\n", df["PROD_TYPE"].value_counts())

# keep vehicles only (drop tires, equipment, child seats)
df = df[df["PROD_TYPE"] == "V"].copy()

# drop columns that are almost always empty or not needed
df = df.drop(columns=["TIRE_SIZE","TIRE_FAIL_TYPE","LOC_OF_TIRE","DOT","SEAT_TYPE",
    "RESTRAINT_TYPE","REPAIRED_YN","FUEL_SYS","MANUF_DT","PURCH_DT","DEALER_CITY",
    "DEALER_STATE","CITY","VIN"])

# standardize text
for c in ["MFR_NAME","MAKETXT","MODELTXT","COMPDESC"]:
    df[c] = df[c].str.strip().str.upper()

# dates
for c in ["FAILDATE","LDATE","DATEA"]:
    df[c] = pd.to_datetime(df[c], format="%Y%m%d", errors="coerce")
df["RECEIVED_YEAR"] = df["LDATE"].dt.year
df["RECEIVED_MONTH"] = df["LDATE"].dt.to_period("M").astype(str)

# numbers (0 in these fields means "not provided")
for c in ["INJURED","DEATHS","MILES","OCCURENCES","NUM_CYLS","VEH_SPEED"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
for c in ["MILES","NUM_CYLS","VEH_SPEED"]:
    df.loc[df[c] == 0, c] = pd.NA

# model year: 9999 means unknown
df["MODEL_YEAR"] = pd.to_numeric(df["YEARTXT"], errors="coerce")
df.loc[(df["MODEL_YEAR"] < 1990) | (df["MODEL_YEAR"] > 2027), "MODEL_YEAR"] = pd.NA
df = df.drop(columns=["YEARTXT"])

# main component group (text before the first colon)
df["COMPONENT"] = df["COMPDESC"].str.split(":").str[0].str.strip()

# severity flags
df["SERIOUS"] = ((df["CRASH"] == "Y") | (df["FIRE"] == "Y") |
                 (df["INJURED"] > 0) | (df["DEATHS"] > 0))

# mileage bands
df["MILEAGE_BAND"] = pd.cut(df["MILES"], [0, 10000, 30000, 60000, 100000, 1e9],
    labels=["0-10K","10-30K","30-60K","60-100K","100K+"])

out = os.path.join(folder, "complaints_clean.csv")
df.to_csv(out, index=False)

print("\nRows after cleaning:", len(df))
print("Serious complaints:", int(df["SERIOUS"].sum()))
print("Deaths:", int(df["DEATHS"].sum()), " Injured:", int(df["INJURED"].sum()))
print("\nTop 15 components:\n", df["COMPONENT"].value_counts().head(15))
print("\nComplaints per year:\n", df["RECEIVED_YEAR"].value_counts().sort_index())
print("\nMake name check (top 30):\n", df["MAKETXT"].value_counts().head(30))