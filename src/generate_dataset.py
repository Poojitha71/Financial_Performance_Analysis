
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. PROJECT PATH
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "dataset" / "financial_data.csv"

# ==========================================
# 2. RANDOM DATA GENERATION
# ==========================================

np.random.seed(42)

number_of_records = 1500

# ==========================================
# 3. CREATE FINANCIAL DATA
# ==========================================

departments = [
    "Sales",
    "Marketing",
    "IT",
    "HR",
    "Operations",
    "Finance"
]

regions = [
    "North",
    "South",
    "East",
    "West",
    "Central"
]

expense_categories = [
    "Salaries",
    "Marketing",
    "Technology",
    "Travel",
    "Operations",
    "Administration"
]

data = pd.DataFrame({

    "Transaction_ID": [
        f"TRX{i:04d}"
        for i in range(1, number_of_records + 1)
    ],

    "Transaction_Date": pd.date_range(
        start="2024-01-01",
        end="2026-12-31",
        periods=number_of_records
    ),

    "Department": np.random.choice(
        departments,
        number_of_records
    ),

    "Region": np.random.choice(
        regions,
        number_of_records
    ),

    "Expense_Category": np.random.choice(
        expense_categories,
        number_of_records
    ),

    "Revenue": np.random.randint(
        10000,
        200000,
        number_of_records
    ),

    "Operating_Expense": np.random.randint(
        3000,
        80000,
        number_of_records
    )
})

# ==========================================
# 4. CALCULATE FINANCIAL METRICS
# ==========================================

data["Gross_Profit"] = (
    data["Revenue"] - data["Operating_Expense"]
)

data["Profit_Margin"] = (
    data["Gross_Profit"] / data["Revenue"]
) * 100

# ==========================================
# 5. SAVE DATASET
# ==========================================

data.to_csv(DATASET_PATH, index=False)

print("Financial dataset generated successfully!")

print("\nDataset Shape:")
print(data.shape)

print("\nFirst Five Records:")
print(data.head())

print("\nDataset Columns:")
print(data.columns.tolist())
