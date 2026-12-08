import pandas as pd
import streamlit as st 
import matplotlib.pyplot as plt
import plotly.express as px 

data = {
     "Product": ["Pizza", "Pasta", "Burger"],
    "Sales": [25000, 18000, 12000],
    "Profit": [8000, 6000, 4000]
}

df = pd.DataFrame(data)

st.title("Sales and Profit Data")
st.dataframe(df)
st.table(df)
st.write(df)

st.metric("Total Sales", df["Sales"].sum(),delta="12%")
st.metric("Total Profit", df["Profit"].sum())

col1,col2 = st.columns(2)
col1.metric("Total Sales", df["Sales"].sum(),delta="12%")
col2.metric("Total Profit", df["Profit"].sum(),delta="8%")
st.write("Sales and Profit Data")

st.bar_chart(df, x="Product", y="Sales")
st.line_chart(df, x="Product", y="Profit")

col2,col3 = st.columns(2)
col2.bar_chart(df, x="Product", y="Sales")
col3.line_chart(df, x="Product", y="Profit")

st.area_chart(df, x="Product", y="Sales")   

fig, ax = plt.subplots()
ax.bar(df["Product"], df["Sales"])
ax.set_title("Product vs Sales.") 
ax.set_xlabel("Product")
ax.set_ylabel("Sales")
st.pyplot(fig)

fig = px.bar(
    df,
    x="Product",
    y="Profit",
    title ="Product and sales "

)

st.plotly_chart(fig)
