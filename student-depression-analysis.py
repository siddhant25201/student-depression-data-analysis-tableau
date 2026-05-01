# Student Depression Analysis Project
# Data Cleaning + Feature Engineering + EDA

# -------------------------------
# 1. Import Libraries
# -------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 2. Load Dataset
# -------------------------------
df = pd.read_csv("Depression Student Dataset.csv")

# -------------------------------
# 3. Initial Exploration
# -------------------------------
print("Shape:", df.shape)
print("\nColumns:\n", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())

# -------------------------------
# 4. Data Cleaning
# -------------------------------

# 🔥 Robust Column Name Cleaning
df.columns = (
    df.columns
    .str.strip()
    .str.replace("?", "", regex=False)
    .str.replace(" ", "_", regex=False)
    .str.replace(r"_+", "_", regex=True)
    .str.strip("_")
    .str.lower()
)

print("\nCleaned Columns:\n", df.columns.tolist())

# Standardize Gender
if "gender" in df.columns:
    df["gender"] = df["gender"].astype(str).str.upper().str[0]

# Handle missing values ONLY if present
if df.isnull().sum().sum() > 0:
    df.ffill(inplace=True)

# Remove duplicates
print("\nDuplicate Rows:", df.duplicated().sum())
df.drop_duplicates(inplace=True)

# Clean categorical columns safely
categorical_cols = [
    "sleep_duration",
    "dietary_habits",
    "have_you_ever_had_suicidal_thoughts",
    "family_history_of_mental_illness",
    "depression"
]

for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip()

# Convert Depression to binary
if "depression" in df.columns:
    df["depression"] = df["depression"].replace({
        "Yes": 1, "No": 0,
        "yes": 1, "no": 0,
        "1": 1, "0": 0
    }).astype(int)

# -------------------------------
# 5. Feature Engineering
# -------------------------------

# Age Groups
if "age" in df.columns:
    def age_group(age):
        if 18 <= age <= 24:
            return "A1"
        elif 25 <= age <= 30:
            return "A2"
        else:
            return "A3"

    df["age_group"] = df["age"].apply(age_group)

# Sleep Duration Mapping
sleep_map = {
    "Less than 5 hours": 1,
    "5-6 hours": 2,
    "7-8 hours": 3,
    "More than 8 hours": 4
}

if "sleep_duration" in df.columns:
    df["sleep_score"] = df["sleep_duration"].map(sleep_map)

# Study Intensity Feature
if all(col in df.columns for col in ["study_hours", "academic_pressure"]):
    df["study_intensity"] = df["study_hours"] * df["academic_pressure"]

# Stress Index
required_cols = ["academic_pressure", "financial_stress", "study_satisfaction"]
if all(col in df.columns for col in required_cols):
    df["stress_index"] = (
        df["academic_pressure"] +
        df["financial_stress"] +
        (5 - df["study_satisfaction"])
    )

# -------------------------------
# 6. Exploratory Data Analysis
# -------------------------------

print("\nSummary Statistics:\n", df.describe())

if "depression" in df.columns:
    print("\nDepression Distribution:\n", df["depression"].value_counts())

# Group Analysis
if all(col in df.columns for col in ["gender", "depression"]):
    print("\nDepression by Gender:\n", df.groupby("gender")["depression"].mean())

if all(col in df.columns for col in ["age_group", "depression"]):
    print("\nDepression by Age Group:\n", df.groupby("age_group")["depression"].mean())

# -------------------------------
# 7. Visualization
# -------------------------------

# 1. Age vs Depression
if all(col in df.columns for col in ["age_group", "depression"]):
    plt.figure()
    df.groupby("age_group")["depression"].mean().plot(kind='bar')
    plt.title("Depression Rate by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Depression Rate")
    plt.show()

# 2. Academic Pressure vs Depression
if all(col in df.columns for col in ["academic_pressure", "depression"]):
    plt.figure()
    df.groupby("academic_pressure")["depression"].mean().plot(kind='line')
    plt.title("Academic Pressure vs Depression")
    plt.xlabel("Academic Pressure")
    plt.ylabel("Depression Rate")
    plt.show()

# 3. Sleep vs Depression
if all(col in df.columns for col in ["sleep_duration", "depression"]):
    plt.figure()
    df.groupby("sleep_duration")["depression"].mean().plot(kind='bar')
    plt.title("Sleep Duration vs Depression")
    plt.xlabel("Sleep Duration")
    plt.ylabel("Depression Rate")
    plt.xticks(rotation=45)
    plt.show()

# 4. Study Hours Distribution
if "study_hours" in df.columns:
    plt.figure()
    df["study_hours"].hist(bins=15)
    plt.title("Study Hours Distribution")
    plt.xlabel("Study Hours")
    plt.ylabel("Frequency")
    plt.show()


# 8. Save Processed Dataset
# -------------------------------
df.to_csv("processed_student_depression.csv", index=False)

print("\n✅ Data processing completed successfully!")