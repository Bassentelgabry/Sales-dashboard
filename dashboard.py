import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# loading data
sales = pd.read_csv("sales_data.csv")
sales["Date"] = pd.to_datetime(sales["Date"])
sales["Month"] = sales["Date"].dt.to_period("M")

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title(" Sales Dashboard")

# =============================
# 1️⃣ summary
# =============================
col1, col2, col3 = st.columns(3)
col1.metric("Total sales", f"${sales['Total'].sum():,.0f}")
col2.metric("إtotal quantity products", f"{sales['Quantity'].sum():,}")
col3.metric("Total diffrent products", sales["Product"].nunique())

## 🟢 Dropdown filter
# =============================
product_list = ["All Products"] + list(sales["Product"].unique())
selected_product = st.selectbox("اختر منتج:", product_list)

# select product
if selected_product != "All Products":
    filtered_sales = sales[sales["Product"] == selected_product]
else:
    filtered_sales = sales

# =============================
# 2️⃣ top products
# =============================
st.subheader("📦 Top Products (by Quantity)")
top_products = sales.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
st.bar_chart(top_products)

# =============================
# 3️⃣ Revenue
# =============================
st.subheader("💰 Revenue by Product")
top_revenue = sales.groupby("Product")["Total"].sum().sort_values(ascending=False)
st.bar_chart(top_revenue)

# =============================
# 4️⃣ Daily sales
# =============================
st.subheader("📆 Daily Sales Trend")
daily_sales = sales.groupby("Date")["Total"].sum()
st.line_chart(daily_sales)

# =============================
# 5️⃣ Monthly sales
# =============================
st.subheader("📅 Monthly Sales")
monthly_sales = sales.groupby("Month")["Total"].sum()

fig, ax = plt.subplots()
monthly_sales.plot(kind="bar", color="skyblue", ax=ax)
ax.set_ylabel("Total Sales")
ax.set_title("Monthly Sales")
st.pyplot(fig)

