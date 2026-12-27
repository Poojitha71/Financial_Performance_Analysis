
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "dataset" / "financial_cleaned.csv"

REPORT_PATH = PROJECT_ROOT / "dataset"

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(DATA_PATH)

df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"]
)

# ==========================================
# 3. MONTHLY FINANCIAL METRICS
# ==========================================

df["Month"] = (
    df["Transaction_Date"]
    .dt.to_period("M")
)

monthly = (
    df.groupby("Month")
    .agg(
        Revenue=("Revenue", "sum"),
        Expenses=("Operating_Expense", "sum"),
        Profit=("Gross_Profit", "sum")
    )
    .reset_index()
    .sort_values("Month")
)

monthly["Revenue_Growth"] = (
    monthly["Revenue"].pct_change() * 100
)

monthly["Profit_Growth"] = (
    monthly["Profit"].pct_change() * 100
)

monthly["Expense_Ratio"] = (
    monthly["Expenses"] / monthly["Revenue"]
) * 100

monthly["Profit_Margin"] = (
    monthly["Profit"] / monthly["Revenue"]
) * 100

monthly["Month"] = monthly["Month"].astype(str)

print("\n========== MONTHLY FINANCIAL METRICS ==========")
print(monthly.head(12))

# ==========================================
# 4. QUARTERLY PERFORMANCE
# ==========================================

df["Quarter"] = (
    df["Transaction_Date"].dt.to_period("Q")
)

quarterly = (
    df.groupby("Quarter")
    .agg(
        Revenue=("Revenue", "sum"),
        Expenses=("Operating_Expense", "sum"),
        Profit=("Gross_Profit", "sum")
    )
    .reset_index()
    .sort_values("Quarter")
)

quarterly["Profit_Margin"] = (
    quarterly["Profit"] / quarterly["Revenue"]
) * 100

quarterly["Quarter"] = quarterly["Quarter"].astype(str)

print("\n========== QUARTERLY PERFORMANCE ==========")
print(quarterly)

# ==========================================
# 5. YEARLY PERFORMANCE
# ==========================================

df["Year"] = df["Transaction_Date"].dt.year

yearly = (
    df.groupby("Year")
    .agg(
        Revenue=("Revenue", "sum"),
        Expenses=("Operating_Expense", "sum"),
        Profit=("Gross_Profit", "sum")
    )
    .reset_index()
    .sort_values("Year")
)

yearly["Profit_Margin"] = (
    yearly["Profit"] / yearly["Revenue"]
) * 100

yearly["Revenue_Growth"] = (
    yearly["Revenue"].pct_change() * 100
)

print("\n========== YEARLY PERFORMANCE ==========")
print(yearly)

# ==========================================
# 6. DEPARTMENT PROFIT CONTRIBUTION
# ==========================================

department = (
    df.groupby("Department")
    .agg(
        Revenue=("Revenue", "sum"),
        Profit=("Gross_Profit", "sum")
    )
    .reset_index()
)

total_profit = department["Profit"].sum()

department["Profit_Contribution"] = (
    department["Profit"] / total_profit
) * 100

department = department.sort_values(
    "Profit_Contribution",
    ascending=False
)

print("\n========== DEPARTMENT PROFIT CONTRIBUTION ==========")
print(department)

# ==========================================
# 7. SAVE REPORTS
# ==========================================

monthly.to_csv(
    REPORT_PATH / "monthly_financial_metrics.csv",
    index=False
)

quarterly.to_csv(
    REPORT_PATH / "quarterly_financial_metrics.csv",
    index=False
)

yearly.to_csv(
    REPORT_PATH / "yearly_financial_metrics.csv",
    index=False
)

department.to_csv(
    REPORT_PATH / "department_profit_contribution.csv",
    index=False
)

print("\nFinancial metrics analysis completed successfully!")
