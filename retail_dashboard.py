# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import sqlite3

# # --- Load data from SQLite or CSV ---
# try:
#     conn = sqlite3.connect("retail_data.db")
#     df = pd.read_sql_query("SELECT * FROM orders", conn)
#     conn.close()
# except Exception:
#     # If DB not available, fallback to CSV
#     df = pd.read_csv("orders.csv")

# st.title("🛍️ Retail Data Analytics Dashboard")
# st.write("Analyze sales data by city, category, and performance trends.")

# # --- Data Preprocessing ---
# df["Total_Sales"] = df["List Price"] * df["Quantity"]

# # Rename columns for consistency
# df.rename(columns={
#     "Order Date": "Order_Date",
#     "Product Id": "Product"
# }, inplace=True)

# # --- Top 5 Cities by Sales ---
# city_sales = df.groupby("City")["Total_Sales"].sum().sort_values(ascending=False).head(5).reset_index()
# st.subheader("🏙️ Top 5 Cities by Total Sales")
# st.dataframe(city_sales)

# fig1 = px.bar(city_sales, x="City", y="Total_Sales", text_auto=True,
#               color="City", title="Top 5 Cities by Total Sales")
# st.plotly_chart(fig1, use_container_width=True)

# # --- Top 5 Categories by Sales ---
# category_sales = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False).head(5).reset_index()
# st.subheader("📦 Top 5 Categories by Total Sales")
# st.dataframe(category_sales)

# fig2 = px.pie(category_sales, values="Total_Sales", names="Category",
#               title="Category-wise Sales Distribution")
# st.plotly_chart(fig2, use_container_width=True)

# # --- Sales Trend Over Time ---
# df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
# sales_trend = df.groupby("Order_Date")["Total_Sales"].sum().reset_index().sort_values("Order_Date")
# st.subheader("📈 Sales Trend Over Time")
# st.dataframe(sales_trend.tail(10))

# fig3 = px.line(sales_trend, x="Order_Date", y="Total_Sales", title="Daily Sales Trend")
# st.plotly_chart(fig3, use_container_width=True)

# # --- Summary Stats ---
# st.subheader("📊 Summary")
# st.metric("Total Sales", f"${df['Total_Sales'].sum():,.2f}")
# st.metric("Total Orders", f"{df['Order Id'].nunique()}")
# st.metric("Unique Cities", f"{df['City'].nunique()}")
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

# -------------------------------------
# 🎯 Title and Description
# -------------------------------------
st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
st.title("🛍️ Retail Data Analytics Dashboard")
st.markdown("Analyze sales data by city, category, and performance trends.")

# -------------------------------------
# 🗂️ Load Data
# -------------------------------------
@st.cache_data
def load_data():
    conn = sqlite3.connect("retail_data.db")
    df = pd.read_sql_query("SELECT * FROM orders", conn)
    conn.close()

    # Compute derived columns
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Discounted Price"] = df["List Price"] * (1 - df["Discount Percent"] / 100)
    df["Total_Sales"] = df["Discounted Price"] * df["Quantity"]
    return df

df = load_data()

# -------------------------------------
# 🧭 Sidebar Filters
# -------------------------------------
st.sidebar.header("Filter Options")

cities = df["City"].unique().tolist()
categories = df["Category"].unique().tolist()
min_date = df["Order Date"].min()
max_date = df["Order Date"].max()

selected_city = st.sidebar.multiselect("Select City", cities, default=cities)
selected_category = st.sidebar.multiselect("Select Category", categories, default=categories)
selected_date = st.sidebar.date_input("Select Date Range", [min_date, max_date])

# Apply filters
filtered_df = df[
    (df["City"].isin(selected_city)) &
    (df["Category"].isin(selected_category)) &
    (df["Order Date"].between(pd.to_datetime(selected_date[0]), pd.to_datetime(selected_date[1])))
]

# -------------------------------------
# 💡 KPIs
# -------------------------------------
total_sales = filtered_df["Total_Sales"].sum()
total_orders = len(filtered_df)
avg_sales = round(filtered_df["Total_Sales"].mean(), 2)
unique_cities = filtered_df["City"].nunique()
top_region = filtered_df.groupby("Region")["Total_Sales"].sum().idxmax()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📦 Total Orders", total_orders)
col3.metric("🛒 Avg Sales per Order", f"${avg_sales:,.2f}")
col4.metric("🌆 Unique Cities", unique_cities)
col5.metric("🏙️ Top Region", top_region)

st.markdown("---")

# -------------------------------------
# 📊 Charts
# -------------------------------------

# 🏙️ Sales by City
sales_by_city = filtered_df.groupby("City")["Total_Sales"].sum().reset_index().sort_values("Total_Sales", ascending=False).head(5)
fig_city = px.bar(
    sales_by_city,
    x="City",
    y="Total_Sales",
    title="🏙️ Top 5 Cities by Total Sales",
    text_auto=True,
    color="City"
)
st.plotly_chart(fig_city, use_container_width=True)

# 📦 Sales by Category
sales_by_category = filtered_df.groupby("Category")["Total_Sales"].sum().reset_index().sort_values("Total_Sales", ascending=False).head(5)
fig_category = px.pie(
    sales_by_category,
    values="Total_Sales",
    names="Category",
    title="📦 Top 5 Categories by Total Sales"
)
st.plotly_chart(fig_category, use_container_width=True)

# 📈 Sales Trend
sales_trend = filtered_df.groupby("Order Date")["Total_Sales"].sum().reset_index()
fig_trend = px.line(
    sales_trend,
    x="Order Date",
    y="Total_Sales",
    title="📈 Sales Trend Over Time",
    markers=True
)
st.plotly_chart(fig_trend, use_container_width=True)

st.markdown("---")

# -------------------------------------
# 🧾 Data Preview
# -------------------------------------
st.subheader("📋 Filtered Data Preview")
st.dataframe(filtered_df.head(20))

# -------------------------------------
# 📥 Download Filtered Data
# -------------------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)
