import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv('job-board-applications.csv')
# print(df.shape)
# print(df.head(),"\n")
# print(df.info(),"\n")
# print(df.isnull().sum(),"\n")
# print(df.duplicated().sum())

# print((df[["application_id","role_category"]].duplicated().sum()))
# duplicate_rows = df[df[["application_id","role_category"]].duplicated(keep=False)]
# print(duplicate_rows)
# no_source=df[df['source'].isnull()]
# print(no_source)
# categorical_cols = [
#     "role_category", "work_mode", "source",
#     "shortlisted", "interviewed", "hired"
# ]

# for col in categorical_cols:
#     print(col, df[col].unique())

# numerical_cols = [
#    'stipend_inr_month','steps_done' ,'days_to_first_reply'
# ]
# for nums in numerical_cols:
#     converted = pd.to_numeric(df[nums], errors='coerce')
#     invalid_entries = df[nums][converted.isnull()]
#     print(f"Invalid entries in {nums}: {invalid_entries.shape[0]}")

# dates = pd.to_datetime(df["applied_on"], errors="coerce")
# print(dates.min(), dates.max())
# print(dates.isnull().sum())


categorical_cols = [
    "role_category",
    "work_mode",
    "source",
    "shortlisted",
    "interviewed",
    "hired"
]

for col in categorical_cols:
    df[col] = (
        df[col]
        .str.strip()
        .str.lower()
        .str.replace("-", "_", regex=False)
    )
df = df.drop_duplicates(subset="application_id", keep="first")
df["source"] = df["source"].fillna("unknown")
df["applied_on"] = pd.to_datetime(df["applied_on"])

print("Shape:", df.shape)

print("Duplicate IDs:",
      df["application_id"].duplicated().sum())

print("Work modes:",
      df["work_mode"].unique())

print("Sources:",
      df["source"].unique())

print("Missing values:\n",
      df.isnull().sum())


df.to_csv("applications_cleaned.csv", index=False)