import pandas as pd
import os

path = "patient.csv"
if not os.path.exists(path):
    print("patient.csv not found!")
    exit(1)

df = pd.read_csv(path)

print("=== Rows and Columns ===")
print(df.shape)

print("\n=== Column Names ===")
print(list(df.columns))

print("\n=== Dataset Info ===")
df.info()

print("\n=== Missing Value Counts ===")
print(df.isnull().sum())

print("\n=== Preprocessed Age Columns (First 5 Rows) ===")
df["age"] = 2020 - df["birth_year"]
print(df[["birth_year", "age"]].head())

# Datetime conversion and Recovery calculation
df["confirmed_date"] = pd.to_datetime(df["confirmed_date"])
df["released_date"] = pd.to_datetime(df["released_date"])
df["recovery_days"] = (df["released_date"] - df["confirmed_date"]).dt.days

print("\n=== Recovery Analysis ===")
print("Average Recovery Days:", round(df["recovery_days"].mean(), 2))

print("\n=== Gender Distribution Count ===")
print(df["sex"].value_counts(dropna=False))

print("\n=== Top Affected Regions ===")
print(df["region"].value_counts().head(5))

print("\n=== Primary Infection Sources ===")
print(df["infection_reason"].value_counts().head(5))

print("\n=== Patient Outcomes Count ===")
print(df["state"].value_counts())
