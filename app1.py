import streamlit as st

cost = 1000
pizza_sold =10
making = 200
profit = (cost - making)*10
st.title("PIZZA SALES DASHBOARD")

st.header("Revenue Analysis")

st.subheader("Monthly Performance")
st.write("Cost of PIZZA: $", cost)
st.write("Pizza Sold: ", pizza_sold)
st.caption("Updated December 2026")

st.markdown("**Revenue increased by 15%.**")

name = st.text_input("Enter your name:")
st.write("Hello, ", name, "!")

flavor = st.selectbox("Select your favorite pizza flavor:", ["Margherita", "Pepperoni", "BBQ Chicken", "Veggie Delight"])
order = st.text_input("Name of the Pizza you love to order:")

number = st.slider("Select the number of pizzas you want to order:", 1, 10, 1)
st.write("your", number, flavor, "is ready to be served!")

thankyou = st.selectbox("Do you want to say thank you?", ["Yes", "No"])
