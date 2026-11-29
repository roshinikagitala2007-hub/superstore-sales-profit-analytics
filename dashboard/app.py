import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib
st.set_page_config(
    page_title="Retail Sales Dashboard",
    layout="wide"
)
df = pd.read_csv("dataset/Sample - Superstore_cleaned.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])
st.title("Retail Sales Dashboard")
# Filters
col1, col2, col3 = st.columns(3)
with col1:
    date_range = st.date_input(
        "Select Date Range",
        value=(df["Order Date"].min().date(),
               df["Order Date"].max().date())
    )
with col2:
    category = st.selectbox(
        "Category",
        ["All"] + sorted(df["Category"].unique().tolist())
    )
with col3:
    region = st.selectbox(
        "Region",
        ["All"] + sorted(df["Region"].unique().tolist())
    )
# Apply filters
filtered_df = df.copy()
if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["Order Date"].dt.date >= date_range[0]) &
        (filtered_df["Order Date"].dt.date <= date_range[1])
    ]
if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]
if region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == region]
# Calculate KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
if total_sales != 0:
    profit_margin = (total_profit / total_sales) * 100
else:
    profit_margin = 0
# KPI Cards
st.subheader("Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Profit Margin", f"{profit_margin:.2f}%")
col4.metric("Units Sold", f"{total_quantity:,.0f}")
# Side-by-side charts
col1, col2 = st.columns(2)
with col1:
    st.subheader("Monthly Sales and Profit")
    monthly_data = filtered_df.copy()
    monthly_data["Month"] = (
        monthly_data["Order Date"].dt.to_period("M").astype(str)
    )
    monthly_analysis = monthly_data.groupby("Month")[
        ["Sales", "Profit"]
    ].sum()
    st.bar_chart(monthly_analysis)
with col2:
    st.subheader("Sales by Category")
    category_sales = filtered_df.groupby("Category")["Sales"].sum()
    fig, ax = plt.subplots()
    ax.pie(
        category_sales,
        labels=category_sales.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )
    ax.set_title("Sales Distribution by Category")
    st.pyplot(fig)
    plt.close(fig)
# Weekly Sales and Sales by Region
col1, col2 = st.columns(2)

with col1:
    st.subheader("Weekly Sales")

    weekly_data = filtered_df.copy()

    weekly_data["Week"] = (
        weekly_data["Order Date"].dt.to_period("W").astype(str)
    )

    weekly_sales = weekly_data.groupby("Week")["Sales"].sum()

    st.bar_chart(weekly_sales)

with col2:
    st.subheader("Sales by Region")

    region_sales = filtered_df.groupby("Region")[
        "Sales"
    ].sum().reset_index()

    region_sales.columns = ["Region", "Total Sales"]

    st.dataframe(
        region_sales,
        use_container_width=True,
        hide_index=True
    )
# Discount Analysis
st.subheader("Discount Analysis")
discount_data = filtered_df.copy()
discount_data["Discount Tier"] = pd.cut(
    discount_data["Discount"],
    bins=[-0.001, 0, 0.2, 0.4, 1],
    labels=["No Discount", "Low", "Medium", "High"]
)
discount_analysis = discount_data.groupby(
    "Discount Tier", observed=True
)[["Sales", "Profit"]].sum()
st.bar_chart(discount_analysis)
st.subheader("Discount Tier Details")
st.dataframe(
    discount_analysis,
    use_container_width=True
)
# Sales and Profit Summary
st.subheader("Sales and Profit Summary")
summary = filtered_df.groupby("Category")[
    ["Sales", "Profit", "Quantity"]
].sum()
summary["Profit Margin"] = (
    summary["Profit"] / summary["Sales"] * 100
)
st.dataframe(
    summary.round(2),
    use_container_width=True
)
# -------- REGRESSION ANALYSIS --------

st.header("Regression Analysis: Discount vs Profit")

# Load existing trained model and metrics
model = joblib.load("models/regression_model.pkl")
metrics = joblib.load("models/regression_metrics.pkl")

# Display evaluation metrics
col1, col2, col3 = st.columns(3)

col1.metric("MAE", f"{metrics['MAE']:.2f}")
col2.metric("MSE", f"{metrics['MSE']:.2f}")
col3.metric("R² Score", f"{metrics['R2 Score']:.4f}")

# Display model equation
st.subheader("Regression Equation")

st.write(
    f"Predicted Profit = {model.intercept_:.2f} "
    f"+ ({model.coef_[0]:.2f} × Discount)"
)

# Display existing regression graph
st.subheader("Actual vs Predicted Profit")

st.image("analysis/regression_result.png")

# Predict profit for a new discount
st.subheader("New Discount Prediction")

discount = st.number_input(
    "Enter discount (0 to 1)",
    min_value=0.0,
    max_value=1.0,
    value=0.30,
    step=0.05
)

if st.button("Predict Profit"):
    new_data = pd.DataFrame({
        "Discount": [discount]
    })

    prediction = model.predict(new_data)

    st.success(
        f"Predicted Profit: {prediction[0]:.2f}"
    )