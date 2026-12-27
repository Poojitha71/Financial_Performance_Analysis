
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import sys

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Financial Performance Analytics",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_PATH = PROJECT_ROOT / "dataset" / "financial_cleaned.csv"

# ==========================================
# 3. IMPORT VISUALIZATIONS
# ==========================================

sys.path.append(str(PROJECT_ROOT / "src"))

from visualizations import (
    revenue_expense_chart,
    monthly_revenue_chart,
    department_profit_chart,
    region_revenue_chart,
    expense_category_chart,
    profit_margin_chart
)

# ==========================================
# 4. LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    data = pd.read_csv(DATA_PATH)

    data["Transaction_Date"] = pd.to_datetime(
        data["Transaction_Date"]
    )

    return data


df = load_data()

# ==========================================
# 5. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF2;
}

h1, h2, h3 {
    color: #142D4E;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E5EAF2;
    box-shadow: 0 3px 12px rgba(20,45,78,0.04);
}

[data-testid="stMetricLabel"] {
    color: #718096;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #142D4E;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 6. DASHBOARD HEADER
# ==========================================
st.markdown("""
<div style="
    background: linear-gradient(120deg, #142D4E, #087F8C);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 20px;
">
<p style="
        color: #B9E6E8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        margin: 0;
    ">
        BUSINESS INTELLIGENCE
    </p>
    <h1 style="
        color: white;
        font-size: 32px;
        margin: 10px 0;
    ">
        Financial Performance Analytics
    </h1>
    <p style="
        color: #E1F2F3;
        font-size: 15px;
        margin: 0;
    ">
        Analyze revenue, expenses, profitability and financial trends.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 7. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Financial Filters")

min_date = df["Transaction_Date"].min().date()
max_date = df["Transaction_Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

departments = sorted(df["Department"].unique())

selected_departments = st.sidebar.multiselect(
    "Select Department",
    departments,
    default=departments
)

regions = sorted(df["Region"].unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

expense_categories = sorted(
    df["Expense_Category"].unique()
)

selected_expenses = st.sidebar.multiselect(
    "Select Expense Category",
    expense_categories,
    default=expense_categories
)

# ==========================================
# 8. APPLY FILTERS
# ==========================================

# ==========================================
# 8. APPLY DATE AND SIDEBAR FILTERS
# ==========================================

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:
        start_date = selected_dates[0]
        end_date = selected_dates[0]

    else:
        start_date = min_date
        end_date = max_date

else:
    start_date = selected_dates
    end_date = selected_dates

filtered_df = df[
    (df["Transaction_Date"].dt.date >= start_date)
    & (df["Transaction_Date"].dt.date <= end_date)
    & (df["Department"].isin(selected_departments))
    & (df["Region"].isin(selected_regions))
    & (df["Expense_Category"].isin(selected_expenses))
].copy()


# ==========================================
# DATE VALIDATION
# ==========================================

if start_date > end_date:

    st.warning(
        "Please select a valid date range. "
        "The start date cannot be after the end date."
    )

    filtered_df = pd.DataFrame(columns=df.columns)

else:

    filtered_df = df[
        (df["Transaction_Date"].dt.date >= start_date)
        & (df["Transaction_Date"].dt.date <= end_date)
        & (df["Department"].isin(selected_departments))
        & (df["Region"].isin(selected_regions))
        & (df["Expense_Category"].isin(selected_expenses))
    ].copy()

# ==========================================
# 9. FINANCIAL KPI CALCULATIONS
# ==========================================

total_revenue = filtered_df["Revenue"].sum()

total_expenses = filtered_df["Operating_Expense"].sum()

total_profit = filtered_df["Gross_Profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

total_transactions = len(filtered_df)

# ==========================================
# FINANCIAL BUSINESS INSIGHTS
# ==========================================

st.divider()
st.subheader("Financial Insights")

if filtered_df.empty:
    st.info("Insights will appear when matching records are available.")

else:
    highest_revenue_department = (
        filtered_df.groupby("Department")["Revenue"]
        .sum()
        .idxmax()
    )

    highest_expense_category = (
        filtered_df.groupby("Expense_Category")["Operating_Expense"]
        .sum()
        .idxmax()
    )

    highest_revenue_region = (
        filtered_df.groupby("Region")["Revenue"]
        .sum()
        .idxmax()
    )

    avg_transaction_revenue = filtered_df["Revenue"].mean()

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:
        st.info(
            f"**Top Revenue Department:** {highest_revenue_department}"
        )

        st.info(
            f"**Highest Expense Category:** {highest_expense_category}"
        )

    with insight_col2:
        st.info(
            f"**Leading Revenue Region:** {highest_revenue_region}"
        )

        st.info(
            f"**Average Revenue per Transaction:** ₹{avg_transaction_revenue:,.2f}"
        )


# ==========================================
# 10. KPI CARDS
# ==========================================

st.divider()

st.subheader("Financial Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "Operating Expenses",
    f"₹{total_expenses:,.0f}"
)

col3.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col4.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

col5.metric(
    "Transactions",
    f"{total_transactions:,}"
)

# ==========================================
# FINANCIAL PERFORMANCE CHARTS
# ==========================================

st.divider()
st.subheader("Financial Performance")

if filtered_df.empty:
    st.warning(
    "No financial records found for your selected filters. "
    "Try changing the date range, department, region, "
    "or expense category."
)

else:
    # Row 1
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.plotly_chart(
            revenue_expense_chart(filtered_df),
            use_container_width=True,
            key="revenue_expense"
        )

    with chart_col2:
        st.plotly_chart(
            monthly_revenue_chart(filtered_df),
            use_container_width=True,
            key="monthly_revenue"
        )

    # Row 2
    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:
        st.plotly_chart(
            department_profit_chart(filtered_df),
            use_container_width=True,
            key="department_profit"
        )

    with chart_col4:
        st.plotly_chart(
            region_revenue_chart(filtered_df),
            use_container_width=True,
            key="region_revenue"
        )

    # Row 3
    chart_col5, chart_col6 = st.columns(2)

    with chart_col5:
        st.plotly_chart(
            expense_category_chart(filtered_df),
            use_container_width=True,
            key="expense_category"
        )

    with chart_col6:
        st.plotly_chart(
            profit_margin_chart(filtered_df),
            use_container_width=True,
            key="profit_margin"
        )

# ==========================================
# DETAILED FINANCIAL REPORTS
# ==========================================

st.divider()
st.subheader("Detailed Financial Reports")

if filtered_df.empty:
    st.info("No financial records available for the selected filters.")

else:
    report_tab1, report_tab2, report_tab3 = st.tabs(
        ["Department Report", "Region Report", "Transaction Details"]
    )

    with report_tab1:
        department_report = (
            filtered_df.groupby("Department")
            .agg(
                Total_Revenue=("Revenue", "sum"),
                Total_Expenses=("Operating_Expense", "sum"),
                Total_Profit=("Gross_Profit", "sum"),
                Transactions=("Transaction_ID", "count")
            )
            .reset_index()
        )

        department_report["Profit_Margin"] = (
            department_report["Total_Profit"]
            / department_report["Total_Revenue"] * 100
        ).round(2)

        st.dataframe(
            department_report,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Department Report",
            data=department_report.to_csv(index=False).encode("utf-8"),
            file_name="department_financial_report.csv",
            mime="text/csv",
            key="download_department"
        )

    with report_tab2:
        region_report = (
            filtered_df.groupby("Region")
            .agg(
                Total_Revenue=("Revenue", "sum"),
                Total_Expenses=("Operating_Expense", "sum"),
                Total_Profit=("Gross_Profit", "sum"),
                Transactions=("Transaction_ID", "count")
            )
            .reset_index()
        )

        region_report["Profit_Margin"] = (
            region_report["Total_Profit"]
            / region_report["Total_Revenue"] * 100
        ).round(2)

        st.dataframe(
            region_report,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Region Report",
            data=region_report.to_csv(index=False).encode("utf-8"),
            file_name="region_financial_report.csv",
            mime="text/csv",
            key="download_region"
        )

    with report_tab3:
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Transaction Data",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="filtered_financial_transactions.csv",
            mime="text/csv",
            key="download_transactions"
        )