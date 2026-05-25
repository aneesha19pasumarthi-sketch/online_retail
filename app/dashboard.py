import streamlit as st

import pandas as pd

import psycopg2

st.title("Online Retail Data Dashboard")

conn = psycopg2.connect(

    dbname="online_retail_db",

    user="postgres",

    password="Aneesha@1234",

    host="localhost",

    port="5432"

)

# Orders

orders_query = "SELECT * FROM orders"

orders_df = pd.read_sql(orders_query, conn)

st.subheader("Orders Data")

st.dataframe(orders_df)

st.subheader("Total Revenue")

st.metric(

    label="Revenue",

    value=f"${orders_df['total_amount'].sum()}"

)

# Customers

customers_query = "SELECT * FROM customers"

customers_df = pd.read_sql(customers_query, conn)

st.subheader("Customers Data")

st.dataframe(customers_df)

# Products

products_query = "SELECT * FROM products"

products_df = pd.read_sql(products_query, conn)

st.subheader("Products Data")

st.dataframe(products_df)

# Order Items

order_items_query = "SELECT * FROM order_items"

order_items_df = pd.read_sql(order_items_query, conn)

st.subheader("Order Items Data")

st.dataframe(order_items_df)
 
 
 