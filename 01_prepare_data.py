import csv, glob, os
import pandas as pd

folder = os.path.dirname(os.path.abspath(__file__))

cols = ["CMPLID","ODINO","MFR_NAME","MAKETXT","MODELTXT","YEARTXT","CRASH","FAILDATE",
"FIRE","INJURED","DEATHS","COMPDESC","CITY","STATE","VIN","DATEA","LDATE","MILES",
"OCCURENCES","CDESCR","CMPL_TYPE","POLICE_RPT_YN","PURCH_DT","ORIG_OWNER_YN",
"ANTI_BRAKES_YN","CRUISE_CONT_YN","NUM_CYLS","DRIVE_TRAIN","FUEL_SYS","FUEL_TYPE",
"TRANS_TYPE","VEH_SPEED","DOT","TIRE_SIZE","LOC_OF_TIRE","TIRE_FAIL_TYPE",
"ORIG_EQUIP_YN","MANUF_DT","SEAT_TYPE","RESTRAINT_TYPE","DEALER_NAME","DEALER_TEL",
"DEALER_CITY","DEALER_STATE","DEALER_ZIP","PROD_TYPE","REPAIRED_YN","MEDICAL_ATTN",
"VEHICLES_TOWED_YN","STATE_OF_INCIDENT","VEHICLE_OPERATOR"]

files = [f for f in glob.glob(os.path.join(folder, "**", "*.txt"), recursive=True)
         if os.path.basename(f).upper() != "CMPL.TXT"]
print("Files found:", files)

frames = []
for f in files:
    print("Reading", os.path.basename(f))
    df = pd.read_csv(f, sep="\t", header=None, names=cols, dtype=str,
                     encoding="latin-1", quoting=csv.QUOTE_NONE,
                     on_bad_lines="warn")
    print("  rows:", len(df))
    frames.append(df)

data = pd.concat(frames, ignore_index=True)

# drop personal / dealer contact columns (not needed, and safer for GitHub)
data = data.drop(columns=["DEALER_NAME","DEALER_TEL","DEALER_ZIP","VEHICLE_OPERATOR"])

out = os.path.join(folder, "complaints_2020_2026.csv")
data.to_csv(out, index=False)
print("Saved:", out)
print(data.shape)
print(data[["CMPLID","MAKETXT","MODELTXT","YEARTXT","COMPDESC","LDATE"]].head())