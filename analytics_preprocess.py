
# ==========================================
# Student Job Board Analytics
# Data Cleaning and Preparation
# ==========================================

import pandas as pd



# 1. Load Dataset
df = pd.read_csv("job-board-applications.csv")
# 1.1 Dataset analysis 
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

# 2. Standardize Categorical Columns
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


# 3. Remove Duplicate Applications
# Each application_id should represent one unique application
df = df.drop_duplicates(subset="application_id", keep="first")


# 4. Handle Missing Values
df["source"] = df["source"].fillna("unknown")


# 5. Convert Date Column
df["applied_on"] = pd.to_datetime(df["applied_on"])


# 6. Validate Cleaned Dataset
print("Dataset Shape:", df.shape)

print("\nDuplicate Application IDs:",
      df["application_id"].duplicated().sum())

print("\nUnique Work Modes:")
print(df["work_mode"].unique())

print("\nUnique Sources:")
print(df["source"].unique())

print("\nMissing Values:")
print(df.isnull().sum())


# 7. Export Cleaned Dataset
df["days_to_first_reply"] = pd.to_numeric(
    df["days_to_first_reply"], errors="coerce"
).astype("Int64")

df["stipend_inr_month"] = pd.to_numeric(
    df["stipend_inr_month"], errors="coerce"
).astype("Int64")

df.to_csv(
    "applications_cleaned.csv",
    index=False,
    na_rep=""
)