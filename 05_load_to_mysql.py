import pandas as pd, os, getpass
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

HOST = "localhost"
USER = "root"          # change if your MySQL username is different
DB = "nhtsa"

password = getpass.getpass("MySQL password (typing is hidden, press Enter after): ")
engine = create_engine(URL.create("mysql+pymysql", username=USER, password=password,
                                  host=HOST, database=DB))

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "complaints_sql.csv"),
                 dtype=str, na_values=["\\N"], keep_default_na=False)

for c in ["MODEL_YEAR", "INJURED", "DEATHS", "MILES", "SERIOUS"]:
    df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
for c in ["FAILDATE", "LDATE"]:
    df[c] = pd.to_datetime(df[c], errors="coerce").dt.date

df = df.astype(object).where(pd.notnull(df), None)

with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE complaints"))

df.to_sql("complaints", engine, if_exists="append", index=False,
          chunksize=5000, method="multi")

with engine.connect() as conn:
    print("Rows in MySQL:", conn.execute(text("SELECT COUNT(*) FROM complaints")).scalar())