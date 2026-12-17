# cmd streamlit run app.py
import streamlit as st

# Task 1
st.title("Welcome to Streamlit!")
name = st.text_input("Enter Your Name")
if st.button("Greet Me"):
    st.write(f"Hello, {name}!")

# task 2
st.title("Price Calculator")
product_price = st.number_input("Enter the price")
discount_percent = st.slider("Select the discount percentage", 0, 50, 0)
if st.button("Calculate Price"):
    discounted_price = product_price*(1-discount_percent/100)
    st.success(
        f"Original Price : {product_price}, Discount: {discount_percent}%, Final Price: {discounted_price}")

# Task 3
product_name = st.sidebar.text_input("Enter the product name: ")
product_category = st.sidebar.selectbox(
    "Select the category: ", ["Electronics", "Cloths", "Food", "Kitchen", "Other"])
product_price2 = st.sidebar.number_input("Enter the product price")
if st.sidebar.button("Add Product"):
    st.sidebar.success("Product Added Successfully")
    st.write(f"Product Details:")
    st.write(f"Name : {product_name}")
    st.write(f"Category : {product_category}")
    st.write(f"Price : {product_price2} ")

# Task 4
st.title("Simple Sales Dashboard")
selected_month = st.selectbox(
    "Months", ["January", "February", "March", "April"])
sales = {"January": 1200,
         "February": 1500,
         "March": 900,
         "April": 2000}
if st.button("Show Sales"):
    st.metric("Sales", sales[selected_month])
st.bar_chart(sales)
