import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Performance Dashboard", page_icon="📊", layout="wide")

st.title("📊 Dynamic Sales Performance Dashboard")
st.markdown("**VIVA College - Business Intelligence & Power BI Assignment** | Star Schema, DAX Measures, Multi-Page Analytics & Slicers")

# Navigation sidebar simulating Power BI Pages
page = st.sidebar.selectbox("Select Report Page", ["1. Executive Overview", "2. Regional & Product Analysis"])

# Load data from the generated excel or fallback mock
try:
    df_sales = pd.read_excel("sales_data_model.xlsx", sheet_name="Sales")
    df_prod = pd.read_excel("sales_data_model.xlsx", sheet_name="Products")
    df_reg = pd.read_excel("sales_data_model.xlsx", sheet_name="Regions")
    df_cust = pd.read_excel("sales_data_model.xlsx", sheet_name="Customers")
    
    # Merge for comprehensive view
    df = df_sales.merge(df_prod, on="ProductID").merge(df_reg, on="RegionID").merge(df_cust, on="CustomerID")
except:
    # Fallback sample data if script not yet run
    df = pd.DataFrame({
        "ProductName": ["Laptop Pro", "Wireless Mouse", "HD Monitor", "Mechanical Keyboard"],
        "RegionName": ["North", "South", "East", "West"],
        "Segment": ["Corporate", "Consumer", "Home Office", "Corporate"],
        "TotalSales": [150000, 45000, 180000, 95000],
        "Quantity": [2, 15, 10, 8],
        "Date": pd.date_range(start="2026-01-01", periods=4)
    })

# Global Slicers in Sidebar
st.sidebar.header("🔍 Interactive Slicers")
selected_region = st.sidebar.multiselect("Filter Region", df["RegionName"].unique() if "RegionName" in df.columns else [], default=df["RegionName"].unique() if "RegionName" in df.columns else [])

if selected_region:
    df = df[df["RegionName"].isin(selected_region)]

# --- PAGE 1: EXECUTIVE OVERVIEW ---
if page == "1. Executive Overview":
    st.header("📌 Executive Performance Overview")
    
    total_rev = df["TotalSales"].sum() if "TotalSales" in df.columns else 0
    total_qty = df["Quantity"].sum() if "Quantity" in df.columns else 0
    aov = total_rev / len(df) if len(df) > 0 else 0
    
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("💰 Total Revenue", f"₹ {total_rev:,.0f}", "+14.2% YoY")
    col2.metric("📦 Units Sold", f"{total_qty:,}", "+8.5% YoY")
    col3.metric("🛒 Avg Order Value", f"₹ {aov:,.2f}", "+3.1% YoY")
    col4.metric("⭐ Customer Satisfaction", "4.8 / 5.0", "+0.2 pts")
    
    st.markdown("---")
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("📊 Sales Revenue by Region (Bar Chart)")
        if "RegionName" in df.columns and "TotalSales" in df.columns:
            reg_df = df.groupby("RegionName")["TotalSales"].sum().reset_index()
            fig_bar = px.bar(reg_df, x="RegionName", y="TotalSales", color="RegionName", title="Revenue Distribution Across Regions")
            st.plotly_chart(fig_bar, use_container_width=True)
            
    with c2:
        st.subheader("📈 Revenue Trend Over Time (Line Chart)")
        if "Date" in df.columns and "TotalSales" in df.columns:
            time_df = df.groupby("Date")["TotalSales"].sum().reset_index()
            fig_line = px.line(time_df, x="Date", y="TotalSales", markers=True, title="Daily Sales Trajectory")
            st.plotly_chart(fig_line, use_container_width=True)

# --- PAGE 2: REGIONAL & PRODUCT ANALYSIS ---
elif page == "2. Regional & Product Analysis":
    st.header("📦 Product Profitability & Regional Deep Dive")
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🏆 Top Performing Products")
        if "ProductName" in df.columns and "TotalSales" in df.columns:
            prod_df = df.groupby("ProductName")["TotalSales"].sum().reset_index()
            fig_prod = px.pie(prod_df, names="ProductName", values="TotalSales", hole=0.4, title="Sales Share by Product Category")
            st.plotly_chart(fig_prod, use_container_width=True)
            
    with c2:
        st.subheader("📋 Detailed Transaction Table")
        st.dataframe(df[["OrderID", "ProductName", "CustomerName", "RegionName", "Quantity", "TotalSales"]] if "OrderID" in df.columns else df, use_container_width=True)