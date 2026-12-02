import pandas as pd
from pathlib import Path

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "raw"
    / "diabetic_data.csv"
)

df = pd.read_csv(
    DATA_PATH,
    na_values=["?"],
    keep_default_na=False,
    dtype={
        "payer_code": "string",
        "diag_1": "string",
        "diag_2": "string",
        "diag_3": "string"
    }
)

print(df.head())

print("\n--- Dataset Dimensions ---")
print(df.shape)

print("\n--- Column Names ---")
print(df.columns.tolist())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Dataset Information ---")
df.info()

print("\n--- Missing Values ---")

missing_count = df.isna().sum()

missing_percentage = (missing_count / len(df)) * 100

missing_summary = pd.DataFrame({
    "missing_count": missing_count,
    "missing_percentage": missing_percentage.round(2)
})

missing_summary = missing_summary[
    missing_summary["missing_count"] > 0
]

print(
    missing_summary.sort_values(
        by="missing_percentage",
        ascending=False
    )
)

print("\n--- Duplicate Records ---")
print("Duplicate rows:", df.duplicated().sum())

print(
    "Duplicate encounter IDs:",
    df["encounter_id"].duplicated().sum()
)

print("\n--- Patient and Encounter Counts ---")
print("Total encounters:", len(df))
print("Unique patients:", df["patient_nbr"].nunique())
print("Unique encounters:", df["encounter_id"].nunique())

print("\n--- Categorical Distributions ---")

categorical_columns = [
    "gender",
    "race",
    "age",
    "readmitted",
    "admission_type_id",
    "discharge_disposition_id",
    "admission_source_id"
]

for column in categorical_columns:
    print(f"\n--- {column} ---")
    print(df[column].value_counts(dropna=False))

print("\n--- Numerical Summary ---")

numerical_columns = [
    "time_in_hospital",
    "num_lab_procedures",
    "num_procedures",
    "num_medications",
    "number_outpatient",
    "number_emergency",
    "number_inpatient",
    "number_diagnoses"
]

print(df[numerical_columns].describe().round(2).T)

print("\n--- Preliminary Healthcare KPIs ---")

average_los = df["time_in_hospital"].mean()

print(f"Average length of stay: {average_los:.2f} days")

readmitted_30 = (df["readmitted"] == "<30").sum()

readmission_rate = (readmitted_30 / len(df)) * 100

print(f"Readmissions under 30 days: {readmitted_30}")
print(f"Preliminary readmission rate: {readmission_rate:.2f}%")

average_medications = df["num_medications"].mean()

print(f"Average medications: {average_medications:.2f}")

print("\n--- Patient Attribute Consistency ---")

patient_attributes = (
    df.groupby("patient_nbr")[["gender", "race", "age"]]
    .nunique()
)

for column in ["gender", "race", "age"]:
    inconsistent_count = (
        patient_attributes[column] > 1
    ).sum()

    print(
        f"Patients with multiple {column} values: "
        f"{inconsistent_count}"
    )
print("\n--- Adjusted Readmission Analysis ---")

excluded_dispositions = [11, 13, 14, 19, 20, 21]

eligible_encounters = df[
    ~df["discharge_disposition_id"].isin(
        excluded_dispositions
    )
]

eligible_readmissions = (
    eligible_encounters["readmitted"] == "<30"
).sum()

adjusted_rate = (
    eligible_readmissions / len(eligible_encounters)
) * 100

print("Total encounters:", len(df))

print(
    "Excluded encounters:",
    len(df) - len(eligible_encounters)
)

print("Remaining encounters:", len(eligible_encounters))

print("Readmissions under 30 days:", eligible_readmissions)

print(f"Adjusted readmission percentage: {adjusted_rate:.2f}%")
