
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_ROOT / "dataset" / "financial_data.csv"

CLEAN_PATH = PROJECT_ROOT / "dataset" / "financial_cleaned.csv"

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(RAW_PATH)

print("Original Dataset Shape:", df.shape)

print("\nFirst Five Records:")
print(df.head())

# ==========================================
# 3. CHECK DATA TYPES
# ==========================================

print("\nData Types:")
print(df.dtypes)

df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"],
    errors="coerce"
)

# ==========================================
# 4. CHECK MISSING VALUES
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())

# ==========================================
# 5. CHECK DUPLICATES
# ==========================================

print("\nDuplicate Records:", df.duplicated().sum())

df = df.drop_duplicates(
    subset=["Transaction_ID"]
)

# ==========================================
# 6. VALIDATE FINANCIAL VALUES
# ==========================================

invalid_revenue = (df["Revenue"] <= 0).sum()

invalid_expense = (df["Operating_Expense"] < 0).sum()

invalid_dates = df["Transaction_Date"].isnull().sum()

print("\nInvalid Revenue Records:", invalid_revenue)
print("Invalid Expense Records:", invalid_expense)
print("Invalid Dates:", invalid_dates)

# ==========================================
# 7. REMOVE INVALID RECORDS
# ==========================================

df = df.dropna(
    subset=[
        "Transaction_Date",
        "Revenue",
        "Operating_Expense"
    ]
)

df = df[
    (df["Revenue"] > 0)
    & (df["Operating_Expense"] >= 0)
].copy()

# ==========================================
# 8. RECALCULATE FINANCIAL METRICS
# ==========================================

df["Gross_Profit"] = (
    df["Revenue"] - df["Operating_Expense"]
)

df["Profit_Margin"] = (
    df["Gross_Profit"] / df["Revenue"]
) * 100

# ==========================================
# 9. SAVE CLEANED DATA
# ==========================================

df.to_csv(CLEAN_PATH, index=False)

print("\nCleaned Dataset Shape:", df.shape)

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\nFinancial data cleaning completed successfully!")
print("\nCleaned Dataset Preview:")
print(df.head())
