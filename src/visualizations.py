
import pandas as pd
import plotly.express as px


# ==========================================
# 1. REVENUE VS EXPENSES
# ==========================================

def revenue_expense_chart(data):

    summary = (
        data.groupby("Department", as_index=False)
        .agg(
            Revenue=("Revenue", "sum"),
            Expenses=("Operating_Expense", "sum")
        )
    )

    chart_data = summary.melt(
        id_vars="Department",
        value_vars=["Revenue", "Expenses"],
        var_name="Financial_Metric",
        value_name="Amount"
    )

    fig = px.bar(
        chart_data,
        x="Department",
        y="Amount",
        color="Financial_Metric",
        barmode="group",
        title="Revenue vs Operating Expenses"
    )

    fig.update_layout(template="plotly_white")

    return fig


# ==========================================
# 2. MONTHLY REVENUE TREND
# ==========================================

def monthly_revenue_chart(data):

    chart_data = data.copy()

    chart_data["Month"] = (
        chart_data["Transaction_Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        chart_data.groupby("Month", as_index=False)
        .agg(
            Revenue=("Revenue", "sum"),
            Profit=("Gross_Profit", "sum")
        )
        .sort_values("Month")
    )

    fig = px.line(
        monthly,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Month",
        yaxis_title="Revenue (₹)"
    )

    return fig


# ==========================================
# 3. DEPARTMENT-WISE PROFIT
# ==========================================

def department_profit_chart(data):

    summary = (
        data.groupby("Department", as_index=False)
        ["Gross_Profit"].sum()
        .sort_values("Gross_Profit", ascending=False)
    )

    fig = px.bar(
        summary,
        x="Department",
        y="Gross_Profit",
        text_auto=".2s",
        title="Department-wise Profit"
    )

    fig.update_layout(template="plotly_white")

    return fig


# ==========================================
# 4. REGION-WISE REVENUE
# ==========================================

def region_revenue_chart(data):

    summary = (
        data.groupby("Region", as_index=False)
        ["Revenue"].sum()
        .sort_values("Revenue", ascending=False)
    )

    fig = px.bar(
        summary,
        x="Region",
        y="Revenue",
        text_auto=".2s",
        title="Region-wise Revenue"
    )

    fig.update_layout(template="plotly_white")

    return fig


# ==========================================
# 5. EXPENSE CATEGORY BREAKDOWN
# ==========================================

def expense_category_chart(data):

    summary = (
        data.groupby("Expense_Category", as_index=False)
        ["Operating_Expense"].sum()
        .sort_values("Operating_Expense", ascending=False)
    )

    fig = px.pie(
        summary,
        names="Expense_Category",
        values="Operating_Expense",
        hole=0.45,
        title="Operating Expense Distribution"
    )

    fig.update_layout(template="plotly_white")

    return fig


# ==========================================
# 6. DEPARTMENT-WISE PROFIT MARGIN
# ==========================================

def profit_margin_chart(data):

    summary = (
        data.groupby("Department", as_index=False)
        .agg(
            Revenue=("Revenue", "sum"),
            Profit=("Gross_Profit", "sum")
        )
    )

    summary["Profit_Margin"] = (
        summary["Profit"] / summary["Revenue"]
    ) * 100

    fig = px.bar(
        summary,
        x="Department",
        y="Profit_Margin",
        text_auto=".2f",
        title="Department-wise Profit Margin"
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_title="Profit Margin (%)"
    )

    return fig
