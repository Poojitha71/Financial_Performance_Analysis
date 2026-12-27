
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATH
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "financial_cleaned.csv"

# ==========================================
# 2. LOAD CLEANED DATA
# ==========================================

df = pd.read_csv(DATA_PATH)

df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"]
)

# ==========================================
# 3. OVERALL FINANCIAL PERFORMANCE
# ==========================================

total_revenue = df["Revenue"].sum()

total_expenses = df["Operating_Expense"].sum()

total_profit = df["Gross_Profit"].sum()

overall_profit_margin = (
    total_profit / total_revenue
) * 100

print("\n========== OVERALL FINANCIAL PERFORMANCE ==========")

print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Total Operating Expenses: ₹{total_expenses:,.2f}")
print(f"Total Profit: ₹{total_profit:,.2f}")
print(f"Overall Profit Margin: {overall_profit_margin:.2f}%")

# ==========================================
# 4. DEPARTMENT-WISE PERFORMANCE
# ==========================================

department_summary = (
    df.groupby("Department")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Expenses=("Operating_Expense", "sum"),
        Total_Profit=("Gross_Profit", "sum"),
        Average_Profit_Margin=("Profit_Margin", "mean")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

print("\n========== DEPARTMENT PERFORMANCE ==========")
print(department_summary)

# ==========================================
# 5. REGION-WISE PERFORMANCE
# ==========================================

region_summary = (
    df.groupby("Region")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Gross_Profit", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

print("\n========== REGION PERFORMANCE ==========")
print(region_summary)

# ==========================================
# 6. EXPENSE CATEGORY ANALYSIS
# ==========================================

expense_summary = (
    df.groupby("Expense_Category")["Operating_Expense"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== EXPENSE CATEGORY ANALYSIS ==========")
print(expense_summary)

# ==========================================
# 7. MONTHLY FINANCIAL ANALYSIS
# ==========================================

df["Month"] = (
    df["Transaction_Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_summary = (
    df.groupby("Month")
    .agg(
        Revenue=("Revenue", "sum"),
        Expenses=("Operating_Expense", "sum"),
        Profit=("Gross_Profit", "sum")
    )
    .reset_index()
    .sort_values("Month")
)

print("\n========== MONTHLY PERFORMANCE ==========")
print(monthly_summary.head(12))

# ==========================================
# 8. SAVE ANALYSIS REPORTS
# ==========================================

REPORT_PATH = PROJECT_ROOT / "dataset"

department_summary.to_csv(
    REPORT_PATH / "department_summary.csv",
    index=False
)

region_summary.to_csv(
    REPORT_PATH / "region_summary.csv",
    index=False
)

expense_summary.to_csv(
    REPORT_PATH / "expense_summary.csv"
)

monthly_summary.to_csv(
    REPORT_PATH / "monthly_summary.csv",
    index=False
)

print("\nFinancial analysis completed successfully!")
