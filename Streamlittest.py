import streamlit as st
import pandas as pd

st.set_page_config(page_title="Simple Order App", layout="centered")

st.title("User, Product & Order Information")

# -----------------------------
# USER INFORMATION
# -----------------------------
st.header("User Information")

user_name = st.text_input("User Name")
user_email = st.text_input("User Email")
user_phone = st.text_input("User Phone")

# -----------------------------
# PRODUCT INFORMATION
# -----------------------------
st.header("Product Information")

product_name = st.text_input("Product Name")
product_price = st.number_input("Product Price", min_value=0.0)
product_category = st.text_input("Product Category")

# -----------------------------
# ORDER INFORMATION
# -----------------------------
st.header("Order Information")

order_id = st.text_input("Order ID")
order_quantity = st.number_input("Order Quantity", min_value=1, step=1)
order_status = st.selectbox(
    "Order Status",
    ["Pending", "Processing", "Shipped", "Delivered"]
)

# -----------------------------
# SUBMIT BUTTON
# -----------------------------
if st.button("Submit"):

    user_data = {
        "User Name": user_name,
        "User Email": user_email,
        "User Phone": user_phone
    }

    product_data = {
        "Product Name": product_name,
        "Product Price": product_price,
        "Product Category": product_category
    }

    order_data = {
        "Order ID": order_id,
        "Order Quantity": order_quantity,
        "Order Status": order_status
    }

    st.success("Data Submitted Successfully!")

    st.subheader("User Details")
    st.table(pd.DataFrame([user_data]))

    st.subheader("Product Details")
    st.table(pd.DataFrame([product_data]))

    st.subheader("Order Details")
    st.table(pd.DataFrame([order_data]))